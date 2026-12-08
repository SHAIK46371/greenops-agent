"""The few GitHub REST calls the agent needs. It can comment, label and trigger a
workflow. It cannot merge, push or delete."""
import requests

API = "https://api.github.com"


class GitHub:
    def __init__(self, repo, token):
        self.repo = repo
        self.s = requests.Session()
        self.s.headers.update({
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        })

    def _url(self, path):
        return f"{API}/repos/{self.repo}{path}"

    def _check(self, r):
        if r.status_code >= 400:
            raise RuntimeError(f"GitHub API {r.request.method} {r.url} -> {r.status_code}: {r.text[:300]}")
        return r

    def get_pr(self, number):
        d = self._check(self.s.get(self._url(f"/pulls/{number}"), timeout=30)).json()
        return {"number": number, "title": d["title"], "author": d["user"]["login"],
                "head_ref": d["head"]["ref"], "labels": [l["name"] for l in d["labels"]]}

    def get_diff(self, number):
        r = self.s.get(self._url(f"/pulls/{number}"), timeout=30,
                       headers={"Accept": "application/vnd.github.v3.diff"})
        return self._check(r).text

    def comment(self, number, body):
        self._check(self.s.post(self._url(f"/issues/{number}/comments"), json={"body": body}, timeout=30))

    def list_comments(self, number):
        r = self._check(self.s.get(self._url(f"/issues/{number}/comments"), params={"per_page": 100}, timeout=30))
        return [c["body"] or "" for c in r.json()]

    def add_label(self, number, label):
        self._check(self.s.post(self._url(f"/issues/{number}/labels"), json={"labels": [label]}, timeout=30))

    def remove_label(self, number, label):
        r = self.s.delete(self._url(f"/issues/{number}/labels/{label}"), timeout=30)
        if r.status_code not in (200, 404):
            self._check(r)

    def deferred_prs(self, label):
        r = self._check(self.s.get(self._url("/issues"), timeout=30,
                                   params={"labels": label, "state": "open", "per_page": 100}))
        return [i["number"] for i in r.json() if "pull_request" in i]

    def dispatch(self, workflow, ref, inputs):
        self._check(self.s.post(self._url(f"/actions/workflows/{workflow}/dispatches"),
                                json={"ref": ref, "inputs": {k: str(v) for k, v in inputs.items()}}, timeout=30))


class FakeGitHub:
    """Stands in for GitHub in tests and in the local demo. Records every action."""

    def __init__(self, diff="", labels=None, author="dev", comments=None):
        self.diff, self.labels, self.author = diff, list(labels or []), author
        self.comments = list(comments or [])
        self.actions = []

    def get_pr(self, number):
        return {"number": number, "title": "Test PR", "author": self.author,
                "head_ref": "feature", "labels": list(self.labels)}

    def get_diff(self, number):
        return self.diff

    def comment(self, number, body):
        self.comments.append(body)
        self.actions.append(("comment", body))

    def list_comments(self, number):
        return list(self.comments)

    def add_label(self, number, label):
        if label not in self.labels:
            self.labels.append(label)
        self.actions.append(("add_label", label))

    def remove_label(self, number, label):
        if label in self.labels:
            self.labels.remove(label)
        self.actions.append(("remove_label", label))

    def deferred_prs(self, label):
        return [1] if label in self.labels else []

    def dispatch(self, workflow, ref, inputs):
        self.actions.append(("dispatch", workflow, ref, dict(inputs)))
