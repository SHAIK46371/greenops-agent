# GreenOps-Agent

A carbon-aware CI/CD agent for GitHub. LD7237 group project, topic 4.

On every pull request the agent:

1. **Reviews the code** for energy waste and suggests a leaner version.
2. **Reads the GB electricity grid** from the NESO Carbon Intensity API.
3. **Holds or starts the heavy job.** Above 200 gCO2/kWh the job waits. It starts by itself when the grid is cleaner, after 12 hours at most, or at once if a person adds the `urgent` label.

The agent only comments, labels and triggers a workflow. It never merges or changes code.

## Quick start on your laptop (no GitHub or AI needed)

```
pip install -r requirements.txt
python -m pytest -q        # 25 tests
python demo.py             # the carbon gate at a high reading, a low reading, and urgent
python -m workloads.measure compare --repeats 5   # before and after measurements
```

## Put it on GitHub

Follow `docs/setup-guide.md`. It takes about 30 minutes.

## Where things are

| Path | What it is |
| --- | --- |
| `agent/review.py` | The agent loop: the model and its four tools |
| `agent/policy.py` | The rule that makes the final run or hold decision |
| `agent/carbon.py` | Grid readings, with a mock mode for demos |
| `agent/run.py`, `agent/release.py` | What runs on a pull request, and on the 30-minute timer |
| `.github/workflows/` | The pipelines |
| `workloads/` | Sample jobs: a wasteful report, its fixed version, a training job, and the measuring tool |
| `tests/` | Automated tests |
| `docs/` | Setup guide, problem statement, architecture, ethics audit, demo runbook, video script |

## Settings

Set these under Settings > Secrets and variables > Actions > Variables.

| Variable | Default | Meaning |
| --- | --- | --- |
| `GREENOPS_THRESHOLD` | 200 | Hold jobs above this many gCO2/kWh |
| `GREENOPS_MAX_WAIT_HOURS` | 12 | Longest a job may be held |
| `MOCK_INTENSITY` | empty | Fake grid reading for demos. Empty means live data |
| `LLM_MODEL` | `gpt-5.4-mini` | Model name at your AI provider |
| `LLM_BASE_URL` | `https://api.openai.com/v1` | Any OpenAI-compatible endpoint |

The API key goes in a repository **secret** called `LLM_API_KEY`. Never put it in a file.

## Known limits

- The grid reading is for Great Britain. GitHub's runners may be in another country, so CO2 figures show what the scheduling would save on a GB machine. They are not the real footprint of a GitHub run.
- Energy figures are CodeCarbon estimates, not meter readings.
- The agent runs on branches of this repository only, not on forks.
- The AI review can be wrong or miss things. It is advice for a human reviewer.

Carbon data: NESO Carbon Intensity API, CC BY 4.0.
