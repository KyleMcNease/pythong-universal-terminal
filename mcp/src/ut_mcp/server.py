
from __future__ import annotations
from fastapi import FastAPI
from pydantic import BaseModel
from universal_terminal.intents import resolve, INTENTS
from universal_terminal.cli import explain as explain_cmd

app = FastAPI(title="Universal Terminal MCP-style API", version="0.1.0")

class NLRequest(BaseModel):
    prompt: str

class RenderResponse(BaseModel):
    command: str
    why: str
    flagged: bool

@app.post("/nl_to_shell", response_model=RenderResponse)
def nl_to_shell(req: NLRequest):
    cmd = resolve(req.prompt)
    if not cmd:
        return RenderResponse(command="", why="No deterministic mapping found.", flagged=False)
    why = explain_cmd(cmd)
    flagged = any(tok in f" {cmd} " for tok in (";", "&&", "|", " sudo ", " rm -rf "))
    return RenderResponse(command=cmd, why=why, flagged=flagged)

@app.get("/list_intents")
def list_intents():
    return [pat.pattern for pat, _ in INTENTS]

@app.post("/explain", response_model=dict)
def explain(req: NLRequest):
    cmd = resolve(req.prompt)
    if not cmd:
        return {"explain": "No deterministic mapping found."}
    return {"explain": explain_cmd(cmd)}

@app.post("/simulate", response_model=dict)
def simulate(req: NLRequest):
    cmd = resolve(req.prompt)
    if not cmd:
        return {"command": "", "simulation": "No deterministic mapping found."}
    return {"command": cmd, "simulation": "This is a dry-run; integrate sandbox exec for effects."}
