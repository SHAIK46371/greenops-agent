"""The rule that decides whether a heavy job runs now or waits.

This is plain code on purpose. The AI may propose a decision, but this
function has the final say, so the outcome is predictable and auditable.
"""
from . import config

RUN = "run_now"
DEFER = "defer"


def decide(intensity, urgent=False, waited_hours=0.0, threshold=None, max_wait=None):
    """Return (decision, reason). `intensity` is None when carbon data is unavailable."""
    threshold = config.THRESHOLD if threshold is None else threshold
    max_wait = config.MAX_WAIT_HOURS if max_wait is None else max_wait
    if urgent:
        return RUN, "The pull request has the `urgent` label, so the carbon hold is skipped."
    if intensity is None:
        return RUN, "Carbon data is unavailable, so the job runs instead of being blocked."
    if waited_hours >= max_wait:
        return RUN, f"The job has waited {waited_hours:.1f} hours, the maximum is {max_wait}."
    if intensity <= threshold:
        return RUN, f"Grid intensity is {intensity} gCO2/kWh, at or below the {threshold} threshold."
    return DEFER, f"Grid intensity is {intensity} gCO2/kWh, above the {threshold} threshold."
