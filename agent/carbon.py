"""Carbon intensity of the GB electricity grid, from the NESO Carbon Intensity API.

Set MOCK_INTENSITY to a number to fake a reading (used for demos and tests).
"""
import os
from datetime import datetime, timezone

import requests

from . import config


class CarbonDataError(Exception):
    """The carbon API could not be read."""


def band(value):
    """Our own simple bands. They are for display only, the policy uses the number."""
    if value < 100:
        return "low"
    if value <= config.THRESHOLD:
        return "moderate"
    if value < 300:
        return "high"
    return "very high"


def _mock():
    raw = os.environ.get("MOCK_INTENSITY", "").strip()
    return int(raw) if raw else None


def _get(path):
    try:
        r = requests.get(config.CARBON_API + path, headers={"Accept": "application/json"}, timeout=15)
        r.raise_for_status()
        return r.json()["data"]
    except Exception as exc:  # network error, bad status, unexpected JSON
        raise CarbonDataError(f"Carbon Intensity API failed: {exc}") from exc


def current_intensity():
    """Return {'intensity': int, 'band': str, 'source': 'mock'|'live', 'from': str, 'to': str}."""
    mock = _mock()
    if mock is not None:
        return {"intensity": mock, "band": band(mock), "source": "mock", "from": "", "to": ""}
    data = _get("/intensity")
    if not data:
        raise CarbonDataError("Carbon Intensity API returned no data")
    row = data[0]
    value = row["intensity"].get("actual")
    if value is None:
        value = row["intensity"].get("forecast")
    if value is None:
        raise CarbonDataError("Carbon Intensity API returned no reading")
    return {"intensity": int(value), "band": band(int(value)), "source": "live",
            "from": row["from"], "to": row["to"]}


def best_window(hours=None):
    """Cleanest half-hour in the next `hours`. Returns None in mock mode or if unavailable."""
    if _mock() is not None:
        return None
    hours = hours or config.MAX_WAIT_HOURS
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    try:
        data = _get(f"/intensity/{now}/fw24h")
    except CarbonDataError:
        return None
    rows = [r for r in data if r["intensity"].get("forecast") is not None][: hours * 2]
    if not rows:
        return None
    best = min(rows, key=lambda r: r["intensity"]["forecast"])
    return {"from": best["from"], "to": best["to"], "forecast": int(best["intensity"]["forecast"])}


if __name__ == "__main__":
    print(current_intensity())
    print("best window:", best_window())
