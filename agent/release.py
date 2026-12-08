"""Runs on a timer. Looks at every held pull request and starts its heavy job
when the grid is clean enough or the job has waited long enough.

  python -m agent.release
"""
import json
import os

from . import config, policy
from .github_api import GitHub
from .run import apply_decision, now_utc, read_grid, waited_hours


def release_all(gh):
    reading = read_grid()
    out = []
    for pr in gh.deferred_prs(config.LABEL_DEFERRED):
        info = gh.get_pr(pr)
        waited = waited_hours(gh.list_comments(pr))
        urgent = config.LABEL_URGENT in info["labels"]
        decision, reason = policy.decide(reading["intensity"] if reading else None, urgent, waited)
        if decision == policy.RUN:
            apply_decision(gh, pr, info, decision, reason, reading)
        record = {"time": now_utc().isoformat(), "pr": pr, "author": info["author"], "mode": "release",
                  "intensity": reading["intensity"] if reading else None,
                  "waited_hours": round(waited, 2), "decision": decision}
        print(json.dumps(record))
        out.append(record)
    if not out:
        print("No held pull requests.")
    return out


if __name__ == "__main__":
    release_all(GitHub(os.environ["GITHUB_REPOSITORY"], os.environ["GITHUB_TOKEN"]))
