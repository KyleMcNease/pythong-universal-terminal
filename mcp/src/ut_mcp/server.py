from __future__ import annotations
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from universal_terminal.intents import resolve, INTENTS
from universal_terminal.cli import explain as explain_text
from universal_terminal.policy import is_red_flag

app = FastAPI(title="Universal Terminal MCP-style API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8088", "http://127.0.0.1:8088"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class NLRequest(BaseModel):
    prompt: str

class RenderResponse(BaseModel):
    command: str
    why: str
    flagged: bool

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/list_intents")
def list_intents():
    return [pat.pattern for pat, _ in INTENTS]

@app.post("/nl_to_shell", response_model=RenderResponse)
def nl_to_shell(req: NLRequest):
    cmd = resolve(req.prompt)
    if not cmd:
        return RenderResponse(command="", why="No deterministic mapping found.", flagged=False)
    why = explain_text(cmd)
    flagged = is_red_flag(cmd)
    return RenderResponse(command=cmd, why=why, flagged=flagged)

@app.post("/policy/flagged", response_model=dict)
def policy_flagged(req: NLRequest):
    cmd = resolve(req.prompt)
    return {"flagged": bool(cmd and is_red_flag(cmd)), "command": cmd or ""}

@app.post("/explain", response_model=dict)
def explain(req: NLRequest):
    cmd = resolve(req.prompt)
    if not cmd:
        return {"explain": "No deterministic mapping found."}
    return {"explain": explain_text(cmd)}

@app.post("/simulate", response_model=dict)
def simulate(req: NLRequest):
    cmd = resolve(req.prompt)
    if not cmd:
        return {"command": "", "simulation": "No deterministic mapping found."}
    return {"command": cmd, "simulation": "This is a dry-run; integrate sandbox exec for effects."}
