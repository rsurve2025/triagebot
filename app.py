"""Label an issue and find likely duplicates. Issue text is only matched, never executed."""
import re

from fastapi import FastAPI
from pydantic import BaseModel

from monitoring import instrument

RULES = {"bug": r"crash|error|fail|broken", "docs": r"docs|readme|typo", "feature": r"add|support|feature"}
app = FastAPI(title="TriageBot")

class Issue(BaseModel):
    title: str
    body: str = ""

class Request(BaseModel):
    issue: Issue
    existing: list[Issue] = []

def words(i: Issue) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", f"{i.title} {i.body}".lower()))

@app.post("/triage")
def triage(r: Request) -> dict:
    text = f"{r.issue.title} {r.issue.body}".lower()
    labels = [name for name, rx in RULES.items() if re.search(rf"\b({rx})", text)]
    mine = words(r.issue)
    dups = [o.title for o in r.existing if len(mine & words(o)) / max(len(mine | words(o)), 1) >= 0.5]
    return {"labels": labels or ["needs-triage"], "duplicates": dups}

instrument(app)
