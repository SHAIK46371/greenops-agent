# Setup guide

Do these steps in order. Each has a check. Do not move on until the check passes.

## 1. Run it on your laptop

1. Install Python 3.11 or newer.
2. Open a terminal in this folder and run `pip install -r requirements.txt`.
3. Run `python -m pytest -q`.
4. Run `python demo.py`.

**Check:** the tests say `25 passed`, and the demo prints `defer`, `run_now`, `run_now`.

## 2. Create the repository

1. On github.com click **New repository**. Name it `greenops-agent`. Choose **Public**. Do not add a README.
2. In the terminal:
   ```
   git init
   git add .
   git commit -m "GreenOps-Agent prototype"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/greenops-agent.git
   git push -u origin main
   ```
3. Settings > Collaborators: add every group member.
4. Settings > Actions > General > Workflow permissions: choose **Read and write permissions**. Save.

**Check:** the Actions tab shows a green **Tests** run.

## 3. Prove the AI model works in the pipeline

1. Actions tab > **Hello agent** > **Run workflow**.
2. Open the run and read the **Call the model** step.

**Check:** the log shows the word `hello` from the model, and the **Read the grid** step prints a number.

**If the model step fails**, do one of these, then run it again:

- *Model not found:* open github.com/marketplace/models, pick a small chat model that supports tool calling, and put its exact name in a repository variable called `LLM_MODEL`.
- *Permission or quota error:* create a paid API key with any OpenAI-compatible provider. Save the key as a repository **secret** called `LLM_API_KEY`, and set variables `LLM_BASE_URL` and `LLM_MODEL` for that provider. Never put the key in a file.

## 4. Create the labels

Issues > Labels > New label. Create three: `urgent`, `carbon-deferred`, `carbon-released`.

**Check:** all three appear in the label list.

## 5. First live pull request

1. Set a repository variable `MOCK_INTENSITY` to `350`.
2. Create a branch, make a small change to `workloads/inefficient_report.py` (for example add a comment line), push it and open a pull request.

**Check:** within a few minutes the pull request has a **GreenOps review** comment naming wasteful code, the `carbon-deferred` label, and a **heavy job held** comment.

3. Change `MOCK_INTENSITY` to `80`. Actions > **GreenOps release** > **Run workflow**.

**Check:** the label changes to `carbon-released`, a **Heavy job** run starts, and when it ends it posts its energy figures on the pull request.

4. Delete the `MOCK_INTENSITY` variable to go back to live grid data.

## 6. Measurements for the presentation

On one laptop, plugged in, with other programs closed:

```
python -m workloads.measure compare --repeats 5
```

Commit `results/runs.csv` and `results/summary.md`. Use only these logged numbers in the slides.

## Running the agent's brain locally with Ollama (optional)

```
ollama pull llama3.1
set LLM_BASE_URL=http://localhost:11434/v1     (Windows; use export on Mac or Linux)
set LLM_MODEL=llama3.1
python -m agent.llm
```
