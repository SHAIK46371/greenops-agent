"""Local demo with no GitHub account and no AI model needed.

  python demo.py

Shows the carbon gate deciding at a high reading, a low reading and with the urgent label.
"""
import os

from agent import config
from agent.github_api import FakeGitHub
from agent.run import handle_pr


def scene(title, intensity, labels):
    os.environ["MOCK_INTENSITY"] = str(intensity)
    gh = FakeGitHub(labels=labels)
    record = handle_pr(gh, 1, mode="gate")
    print(f"\n=== {title} ===")
    print(f"grid: {intensity} gCO2/kWh, threshold: {config.THRESHOLD}, labels before: {labels}")
    print(f"decision: {record['decision']}")
    for a in gh.actions:
        print("  action:", a[0], a[1] if a[0] != "comment" else a[1].splitlines()[0])


if __name__ == "__main__":
    scene("High-carbon grid", 350, [])
    scene("Low-carbon grid", 80, [])
    scene("High-carbon grid but urgent", 350, ["urgent"])
