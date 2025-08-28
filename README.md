
# Universal Terminal (NL → Safe Shell)

A humane, cross‑platform terminal layer that translates natural language into **safe, auditable** shell commands.
- Deterministic, offline intent grammar for the top workflows.
- LLM fallback (suggest‑only; never auto‑exec) with red‑flag safety.
- MCP-style local server so agents can call safe tools.
- Floating widget prototype (web) + Tauri desktop path.
- Packaging & CI to ship as a real product.

## Quickstart (CLI)
```bash
# macOS/Linux
python3 -m venv .venv && source .venv/bin/activate
pip install -e cli
ut intents
ut render "make folder demo"
ut run "open README.md"
```

## Quickstart (MCP-style server)
```bash
cd mcp
pip install -e .
uvicorn ut_mcp.server:app --reload
# then visit http://127.0.0.1:8000/docs
```

## Widget (web prototype)
```bash
# simple static page that calls the local MCP server
python -m http.server -d widget/web-proto 8088
# open http://localhost:8088
```

See `docs/QUICKSTART.md` for full instructions.
