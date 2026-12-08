# Decisions

| Decision | Choice | Rejected, and why |
| --- | --- | --- |
| Build route | Code: GitHub Actions and Python | Low-code tools, because a real pull request in a real pipeline shows AI integration better and costs nothing |
| Repository | Public | Private, because public repositories get free pipeline minutes |
| Model | OpenAI `gpt-5.4-mini` through an API key held as a repository secret. Any OpenAI-compatible endpoint works | GitHub Models, the first choice, because GitHub retired it on 30 July 2026. A local model (Ollama), because it cannot run inside GitHub's hosted pipeline |
| Agent design | A plain Python loop with four tools | A large agent framework, because it adds setup and hides how the agent works |
| Who decides | The AI proposes, `agent/policy.py` decides, a person can override with `urgent` | Letting the AI decide alone, because the outcome must be predictable and explainable |
| Code changes | Suggestions in a comment only | Automatic commits, because a person must stay responsible for the code |
| Holding a job | The heavy job starts only when triggered. A timer checks every 30 minutes | Waiting inside a running job, because that burns compute while idle |
| Threshold | Hold above 200 gCO2/kWh, release after 12 hours at most | Tune after a week of logged readings, then freeze |
| When data is missing | Run the job | Blocking, because a carbon tool must never stop a team from shipping |
| Demo | `MOCK_INTENSITY` variable fakes the grid | Waiting for the real grid to change on recording day |
