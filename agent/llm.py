"""One function that talks to any OpenAI-compatible chat endpoint."""
import os

import requests

from . import config


def chat(messages, tools=None):
    """Send the conversation, return the assistant message as a dict."""
    key = os.environ.get("LLM_API_KEY") or os.environ.get("GITHUB_TOKEN") or "none"
    body = {"model": config.LLM_MODEL, "messages": messages, "temperature": 0.2}
    if tools:
        body["tools"] = tools
    r = requests.post(f"{config.LLM_BASE_URL}/chat/completions", json=body, timeout=120,
                      headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    if r.status_code >= 400:
        raise RuntimeError(f"Model call failed ({r.status_code}): {r.text[:300]}")
    return r.json()["choices"][0]["message"]


if __name__ == "__main__":
    print(chat([{"role": "user", "content": "Reply with the single word: hello"}]).get("content"))
