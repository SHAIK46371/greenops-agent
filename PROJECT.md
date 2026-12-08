# PROJECT.md: read this first

**What this is:** GreenOps-Agent, the LD7237 group project prototype (topic 4). Deadline 21 January 2027, 16:00.

**State on 8 December 2026:** the code is written and passes 25 automated tests on a laptop. It has NOT yet been run on GitHub with a real AI model. That is the next step.

**Next steps, in order**
1. Follow `docs/setup-guide.md` steps 1 to 5.
2. Run the measurements (step 6) and commit `results/`.
3. Fill the TO RUN rows in `docs/ethics-audit.md` and get two outside testers.
4. Record the clips in `docs/demo-runbook.md`, then the video from `docs/video-script.md`.
5. Build the slides from the logged results.

**Rules that must not be broken**
- The agent never merges, pushes or changes code.
- `agent/policy.py` makes the final run or hold decision, not the model.
- No secret or key is ever committed.
- No number goes in a slide unless it is in `results/`.

**Unverified assumptions to check in setup step 3**
- The model name `openai/gpt-4o-mini` is still in the GitHub Models catalogue and supports tool calling.
- The workflow permission `models: read` is accepted for this account.
