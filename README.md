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

## Also included
`python mcp_server.py` runs MCP tools against a fake GitHub (in memory). This replaces the MCP item above; real GitHub access is still missing.

## Monitoring and docs
`/metrics` is scraped by Prometheus (`docker compose up`, port 9090). Grafana, tracing and alert delivery are not set up.
Eval: `PYTHONPATH=. python evals/run.py`.
See `docs/decisions.md` and `docs/spikes.md`.
