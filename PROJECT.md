# PROJECT.md: read this first

**What this is:** GreenOps-Agent, the LD7237 group project prototype (topic 4). Deadline 21 January 2027, 16:00.

**State on 8 December 2026:** the repository is live at github.com/johnpaul-udonte/greenops-agent and the whole loop has run once for real. On pull request #1 the agent posted an AI review, held the heavy job at a demo reading of 350, released it at a demo reading of 80, and the heavy job reported its energy use.

**Next steps, in order**
1. Delete the `MOCK_INTENSITY` variable when not recording a demo, so the agent reads the live grid.
2. Create the `urgent` label and test the override on a held pull request.
3. Run the measurements (setup guide step 6) and commit `results/`.
4. Fill the TO RUN rows in `docs/ethics-audit.md` and get two outside testers.
5. Record the clips in `docs/demo-runbook.md`, then the video from `docs/video-script.md`.
6. Build the slides from the logged results.

**Rules that must not be broken**
- The agent never merges, pushes or changes code.
- `agent/policy.py` makes the final run or hold decision, not the model.
- No secret or key is ever committed.
- No number goes in a slide unless it is in `results/`.

**Things that changed from the first plan**
- GitHub Models was retired on 30 July 2026, so the agent uses OpenAI (`gpt-5.4-mini`) with a key stored as the secret `LLM_API_KEY`. Each review costs about one US cent.
- In its first live review the agent found two of three planted wastes and missed the third. This is recorded in `docs/ethics-audit.md`.
