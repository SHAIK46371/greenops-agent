# Demo runbook

Record three short clips. Use `MOCK_INTENSITY` so the grid does what you need.

## Before recording

- Step 5 of the setup guide has passed at least once.
- Browser zoom at 125%. Close other tabs. Hide bookmarks.
- Have a branch ready with a small change to `workloads/inefficient_report.py`.

## Clip 1: the agent reviews the code (about 75 seconds)

1. Set `MOCK_INTENSITY` to `350`.
2. Open the pull request. Show the diff briefly.
3. Wait for the **GreenOps review** comment. Scroll through it slowly.
4. Point at: the named function, the reason, the suggested code, the AI signature.

## Clip 2: the job is held (about 60 seconds)

1. Same pull request. Show the `carbon-deferred` label and the **heavy job held** comment.
2. Point at: the reading (350), the threshold (200), the 12-hour promise, the `urgent` instruction.
3. Open the Actions run summary and show the JSON decision record.

## Clip 3: the job is released (about 75 seconds)

1. Change `MOCK_INTENSITY` to `80`.
2. Actions > **GreenOps release** > **Run workflow**.
3. Back on the pull request: the label is now `carbon-released` and a **Heavy job** run has started.
4. When it ends, show the energy and CO2 comment.

## Optional clip: urgent override (about 30 seconds)

Set `MOCK_INTENSITY` back to `350`, open a second pull request, let it be held, then add the `urgent` label. The job starts.

## After recording

Delete the `MOCK_INTENSITY` variable.
