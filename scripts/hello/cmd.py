from __future__ import annotations


def run(app, script, params):
    subject = (params.get("subject") or "world").strip()
    return {"text": f"Hello {subject} from scripts/hello"}
