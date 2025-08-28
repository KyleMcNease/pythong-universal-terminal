
# Quickstart

## 1) CLI
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e cli
ut intents
ut render "make folder sandbox/alpha"
ut explain-cmd "make folder sandbox/alpha"
ut run "move README.md to sandbox/alpha"
```

## 2) MCP-style Server
```bash
cd mcp
pip install -e .
uvicorn ut_mcp.server:app --reload  # http://127.0.0.1:8000/docs
```

## 3) Web Widget Prototype
Start the server above, then:
```bash
python -m http.server -d widget/web-proto 8088
# Open http://localhost:8088 and try a few commands
```

## 4) Packaging (local dev)
- CLI editable install: `pip install -e cli`
- Server editable install: `pip install -e mcp`
