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

**Check:** the Actions tab shows a green **Tests** run.

## 3. Connect the AI model

The agent works with any OpenAI-compatible provider. This project uses OpenAI.

1. Create an API key at your provider, for this project only, with a spending limit (5 US dollars is plenty).
2. Settings > Secrets and variables > Actions > **New repository secret**. Name: `LLM_API_KEY`. Paste the key. Never put the key in a file or a chat.
3. Same page, **Variables** tab. Add `LLM_BASE_URL` = `https://api.openai.com/v1` and `LLM_MODEL` = `gpt-5.4-mini`.
4. Actions tab > **Hello agent** > **Run workflow**.

**Check:** the run goes green. The **Call the model** step prints `hello` and the **Read the grid** step prints a number.

**If the model step fails:** read the error in the log. A 401 means the key is wrong. A 404 means the model name is wrong for that provider. A 429 means the account has no credit or hit its limit.

## 4. Create the urgent label

Issues > Labels > New label. Create `urgent`. The agent creates `carbon-deferred` and `carbon-released` by itself the first time it uses them.

**Check:** `urgent` appears in the label list.

## 5. First live pull request

1. Set a repository variable `MOCK_INTENSITY` to `350`.
2. Create a branch, add a file with some wasteful code (or copy `workloads/inefficient_report.py` under a new name), and open a pull request.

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
