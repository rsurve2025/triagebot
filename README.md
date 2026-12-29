# TriageBot
Labels issues and flags likely duplicates using rules.

## Run locally (Python 3.12)
    python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    uvicorn app:app --reload    # http://localhost:8000/docs
Test: `ruff check . && python -m pytest -q`

Try: POST /triage with an issue title.

## Not built yet
Models, MCP server, GitHub access, sandbox, code fixing, draft PRs.
