"""Measure the time, energy and estimated CO2 of a workload.

  python -m workloads.measure run --workload train_model --condition live --grid-intensity 230
  python -m workloads.measure compare --repeats 5
  python -m workloads.measure summary

Energy comes from CodeCarbon. On machines without a power sensor CodeCarbon
estimates energy from CPU and memory use, so treat the figures as estimates.
Estimated CO2 = energy (kWh) x grid intensity (gCO2/kWh).
"""
import argparse
import csv
import importlib
import os
import time
from collections import defaultdict
from datetime import datetime, timezone

RESULTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "results")
RUNS = os.path.join(RESULTS, "runs.csv")
FIELDS = ["time", "workload", "condition", "seconds", "energy_kwh", "grid_gco2_per_kwh",
          "est_gco2", "method"]


def measure(workload):
    """Run workloads/<workload>.py once. Returns (seconds, energy_kwh, method)."""
    fn = importlib.import_module(f"workloads.{workload}").main
    tracker = None
    try:
        from codecarbon import OfflineEmissionsTracker
        tracker = OfflineEmissionsTracker(country_iso_code="GBR", save_to_file=False,
                                          log_level="error", measure_power_secs=1)
        tracker.start()
    except Exception:
        tracker = None
    t0, c0 = time.perf_counter(), time.process_time()
    fn()
    seconds, cpu = time.perf_counter() - t0, time.process_time() - c0
    if tracker is not None:
        tracker.stop()
        energy = getattr(tracker.final_emissions_data, "energy_consumed", None)
        if energy:
            return seconds, float(energy), "codecarbon"
    return seconds, cpu * 45 / 3_600_000, "fallback: CPU seconds x 45 W"


def record(workload, condition, grid):
    seconds, energy, method = measure(workload)
    row = {"time": datetime.now(timezone.utc).isoformat(timespec="seconds"), "workload": workload,
           "condition": condition, "seconds": round(seconds, 3), "energy_kwh": f"{energy:.8f}",
           "grid_gco2_per_kwh": grid, "est_gco2": f"{energy * grid:.5f}", "method": method}
    os.makedirs(RESULTS, exist_ok=True)
    new = not os.path.exists(RUNS)
    with open(RUNS, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerow(row)
    return row


def summary():
    groups = defaultdict(list)
    with open(RUNS, newline="") as f:
        for r in csv.DictReader(f):
            groups[(r["workload"], r["condition"], r["grid_gco2_per_kwh"])].append(r)
    lines = ["# Results summary", "",
             "Means over the logged runs in `results/runs.csv`. Energy is a CodeCarbon estimate.", "",
             "| Workload | Condition | Grid gCO2/kWh | Runs | Mean seconds | Mean energy (Wh) | Mean est. CO2 (g) |",
             "| --- | --- | --- | --- | --- | --- | --- |"]
    for (wl, cond, grid), rows in sorted(groups.items()):
        n = len(rows)
        s = sum(float(r["seconds"]) for r in rows) / n
        e = sum(float(r["energy_kwh"]) for r in rows) / n * 1000
        g = sum(float(r["est_gco2"]) for r in rows) / n
        lines.append(f"| {wl} | {cond} | {grid} | {n} | {s:.2f} | {e:.4f} | {g:.4f} |")
    text = "\n".join(lines) + "\n"
    with open(os.path.join(RESULTS, "summary.md"), "w") as f:
        f.write(text)
    return text


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--workload", default="train_model")
    r.add_argument("--condition", default="live")
    r.add_argument("--grid-intensity", type=float, default=200)
    c = sub.add_parser("compare")
    c.add_argument("--repeats", type=int, default=5)
    c.add_argument("--high", type=float, default=350)
    c.add_argument("--low", type=float, default=80)
    sub.add_parser("summary")
    a = ap.parse_args()
    if a.cmd == "run":
        print(record(a.workload, a.condition, a.grid_intensity))
    elif a.cmd == "compare":
        for i in range(a.repeats):
            print(f"repeat {i + 1} of {a.repeats}")
            record("inefficient_report", "before refactor", a.high)
            record("efficient_report", "after refactor", a.high)
            record("train_model", "run on high-carbon grid", a.high)
            record("train_model", "deferred to low-carbon grid", a.low)
    print(summary())


if __name__ == "__main__":
    main()
