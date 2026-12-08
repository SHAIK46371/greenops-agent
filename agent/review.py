"""The agent loop. The model is given four tools and chooses which to call.

Tools:
  get_pr_diff           read the code changes
  get_carbon_intensity  read the grid now and the cleanest upcoming window
  post_review           post one review comment on the pull request
  propose_job_decision  propose run_now or defer for the heavy job

The model's job decision is only a proposal. agent/policy.py has the final say.
"""
import json

from . import carbon, config, policy

SYSTEM_PROMPT = """You are GreenOps-Agent, a DevOps assistant that reduces the energy and carbon cost of software.

For this pull request do the following, using the tools:
1. Call get_pr_diff to read the changes.
2. Call get_carbon_intensity to read the electricity grid.
3. Call post_review exactly once with a review written in GitHub Markdown.
4. Call propose_job_decision exactly once.

Review rules:
- Look only for code that wastes compute: nested loops that should be a dictionary or set lookup,
  database queries inside loops, loading whole files or tables when part is needed, repeated work
  that could be cached, needless copies of large data.
- For each finding give: the file and function, one sentence on why it wastes energy, and a
  corrected version in a fenced code block.
- Report only what you can see in the diff. Do not invent problems. If there is no waste, say
  "No energy issues found."
- Do not comment on style, naming or formatting.
- Keep the review under 400 words.

Job decision rules:
- Propose "defer" when the grid intensity is above the threshold and the pull request is not urgent.
- Otherwise propose "run_now".
- Give a one-sentence reason.

You only suggest. You never merge or change code yourself."""

TOOLS = [
    {"type": "function", "function": {
        "name": "get_pr_diff", "description": "Return the unified diff of the pull request.",
        "parameters": {"type": "object", "properties": {}}}},
    {"type": "function", "function": {
        "name": "get_carbon_intensity",
        "description": "Return current GB grid carbon intensity in gCO2/kWh, the hold threshold, "
                       "whether the PR is urgent, and the cleanest forecast window.",
        "parameters": {"type": "object", "properties": {}}}},
    {"type": "function", "function": {
        "name": "post_review", "description": "Post the review comment on the pull request. Call once.",
        "parameters": {"type": "object", "properties": {"body": {"type": "string"}}, "required": ["body"]}}},
    {"type": "function", "function": {
        "name": "propose_job_decision", "description": "Propose whether the heavy job runs now or is deferred.",
        "parameters": {"type": "object", "properties": {
            "decision": {"type": "string", "enum": [policy.RUN, policy.DEFER]},
            "reason": {"type": "string"}}, "required": ["decision", "reason"]}}},
]


def run_agent(gh, pr, chat, urgent=False):
    """Run the loop. Returns {'review_posted', 'proposal', 'reason', 'trace', 'error'}."""
    state = {"review_posted": False, "proposal": None, "reason": "", "trace": [], "error": None}

    def call_tool(name, args):
        if name == "get_pr_diff":
            diff = gh.get_diff(pr)
            if len(diff) > config.MAX_DIFF_CHARS:
                diff = diff[: config.MAX_DIFF_CHARS] + "\n[diff truncated]"
            return diff or "(empty diff)"
        if name == "get_carbon_intensity":
            try:
                now = carbon.current_intensity()
            except carbon.CarbonDataError as exc:
                return json.dumps({"error": str(exc)})
            return json.dumps({"now": now, "threshold": config.THRESHOLD, "urgent": urgent,
                               "best_window": carbon.best_window()})
        if name == "post_review":
            if state["review_posted"]:
                return "A review was already posted. Do not post another."
            body = (args.get("body") or "").strip()
            if not body:
                return "Error: body is empty."
            gh.comment(pr, "## GreenOps review\n\n" + body + config.SIGNATURE)
            state["review_posted"] = True
            return "Review posted."
        if name == "propose_job_decision":
            if args.get("decision") not in (policy.RUN, policy.DEFER):
                return "Error: decision must be run_now or defer."
            state["proposal"], state["reason"] = args["decision"], args.get("reason", "")
            return "Proposal recorded. The policy check makes the final decision."
        return f"Error: unknown tool {name}"

    messages = [{"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Review pull request #{pr}."}]
    try:
        for _ in range(config.MAX_TURNS):
            msg = chat(messages, TOOLS)
            calls = msg.get("tool_calls") or []
            messages.append({"role": "assistant", "content": msg.get("content") or "", "tool_calls": calls}
                            if calls else {"role": "assistant", "content": msg.get("content") or ""})
            if not calls:
                break
            for c in calls:
                name = c["function"]["name"]
                try:
                    args = json.loads(c["function"].get("arguments") or "{}")
                except json.JSONDecodeError:
                    args = {}
                result = call_tool(name, args)
                state["trace"].append(name)
                messages.append({"role": "tool", "tool_call_id": c.get("id", name), "content": result})
            if state["review_posted"] and state["proposal"]:
                break
    except Exception as exc:  # model down, rate limit, bad response
        state["error"] = str(exc)
    return state
