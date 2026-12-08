"""Entry point for a pull request event.

  python -m agent.run --pr 12 --mode full   review the code and decide on the heavy job
  python -m agent.run --pr 12 --mode gate   decide on the heavy job only (used when a label changes)
"""
import argparse
import json
import os
import re
from datetime import datetime, timezone

from . import carbon, config, llm, policy, review
from .github_api import GitHub

MARKER_RE = re.compile(r"<!-- greenops:deferred_at=([^ ]+) -->")


def now_utc():
    return datetime.now(timezone.utc)


def waited_hours(comments, now=None):
    """Hours since the first hold comment, or 0 if the PR was never held."""
    now = now or now_utc()
    stamps = [m.group(1) for c in comments for m in MARKER_RE.finditer(c)]
    if not stamps:
        return 0.0
    first = min(datetime.fromisoformat(s) for s in stamps)
    return max(0.0, (now - first).total_seconds() / 3600)


def apply_decision(gh, pr, info, decision, reason, reading, note=""):
    """Carry out the final decision on GitHub. Returns the decision."""
    already_deferred = config.LABEL_DEFERRED in info["labels"]
    value = reading["intensity"] if reading else ""
    if decision == policy.RUN:
        gh.dispatch(config.HEAVY_WORKFLOW, info["head_ref"],
                    {"pr_number": pr, "grid_intensity": value, "reason": reason})
        gh.remove_label(pr, config.LABEL_DEFERRED)
        gh.add_label(pr, config.LABEL_RELEASED)
        gh.comment(pr, f"### GreenOps: heavy job started\n\n{reason}{note}{config.SIGNATURE}")
    elif not already_deferred:
        gh.remove_label(pr, config.LABEL_RELEASED)
        gh.add_label(pr, config.LABEL_DEFERRED)
        window = carbon.best_window()
        hint = (f"\n\nCleanest forecast window in the next {config.MAX_WAIT_HOURS} hours: "
                f"{window['from']} at about {window['forecast']} gCO2/kWh." if window else "")
        gh.comment(pr, (
            f"### GreenOps: heavy job held\n\n{reason}{hint}\n\n"
            f"It will start by itself when the grid is cleaner, or after {config.MAX_WAIT_HOURS} hours at most. "
            f"Add the `{config.LABEL_URGENT}` label to run it now.{note}{config.SIGNATURE}\n"
            + config.MARKER.format(ts=now_utc().isoformat())))
    return decision


def read_grid():
    try:
        return carbon.current_intensity()
    except carbon.CarbonDataError as exc:
        print(f"warning: {exc}")
        return None


def handle_pr(gh, pr, mode="full", chat=llm.chat):
    info = gh.get_pr(pr)
    urgent = config.LABEL_URGENT in info["labels"]
    result = {"review_posted": False, "proposal": None, "trace": [], "error": None}
    if mode == "full":
        result = review.run_agent(gh, pr, chat, urgent=urgent)
        if not result["review_posted"]:
            why = result["error"] or "the model did not return a review"
            gh.comment(pr, f"## GreenOps review\n\nNo AI review was produced for this run ({why}). "
                           f"The carbon check below still applies.{config.SIGNATURE}")

    reading = read_grid()
    waited = waited_hours(gh.list_comments(pr))
    decision, reason = policy.decide(reading["intensity"] if reading else None, urgent, waited)
    note = ""
    if result["proposal"] and result["proposal"] != decision:
        note = (f"\n\nNote: the AI proposed `{result['proposal']}`. The policy check overrode it.")
    apply_decision(gh, pr, info, decision, reason, reading, note)

    record = {"time": now_utc().isoformat(), "pr": pr, "author": info["author"], "mode": mode,
              "intensity": reading["intensity"] if reading else None,
              "source": reading["source"] if reading else "unavailable",
              "urgent": urgent, "waited_hours": round(waited, 2), "ai_proposal": result["proposal"],
              "decision": decision, "review_posted": result["review_posted"],
              "tools_called": result["trace"], "agent_error": result["error"]}
    print(json.dumps(record))
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write("### GreenOps decision\n\n```json\n" + json.dumps(record, indent=2) + "\n```\n")
    return record


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pr", type=int, required=True)
    ap.add_argument("--mode", choices=["full", "gate"], default="full")
    a = ap.parse_args()
    gh = GitHub(os.environ["GITHUB_REPOSITORY"], os.environ["GITHUB_TOKEN"])
    handle_pr(gh, a.pr, a.mode)


if __name__ == "__main__":
    main()
