
from __future__ import annotations
import subprocess, sys
import typer
from rich import print as rprint
from pydantic import BaseModel
from .intents import resolve, INTENTS
from .policy import is_red_flag

app = typer.Typer(help="Universal Terminal: NL → safe shell")

class RenderResult(BaseModel):
    command: str
    why: str

def explain(cmd: str) -> str:
    if "mkdir -p" in cmd: return "Create directory (parents if needed)."
    if cmd.startswith("mv "): return "Move or rename file/folder."
    if cmd.startswith("cp -R "): return "Copy recursively (include dirs)."
    if cmd.startswith("find "): return "Find files by name from current directory."
    if cmd.startswith("ls "): return "List directory (long, all, human-readable)."
    if cmd.startswith("open ") or "xdg-open" in cmd or cmd.startswith("start "): return "Open with default app."
    return "Proposed shell command."

@app.command()
def intents():
    """List supported deterministic intents."""
    for pat, _ in INTENTS:
        rprint(f"- [cyan]{pat.pattern}[/cyan]")

@app.command()
def render(q: str):
    """Render a shell command from natural language (no execution)."""
    cmd = resolve(q)
    if not cmd:
        rprint("[yellow]I couldn't resolve that deterministically. Try a verb like open/make/move/find.[/yellow]")
        raise typer.Exit(code=1)
    why = explain(cmd)
    rprint(f"[bold]→ {cmd}[/bold]\n   {why}")
    if is_red_flag(cmd):
        rprint("[red]⚠ flagged: complex or potentially destructive. Review carefully.[/red]")

@app.command(name="run")
def run_cmd(q: str, yes: bool = typer.Option(False, "--yes", "-y", help="Run without confirmation (not recommended).")):
    """Render, show explanation, then (optionally) execute after confirmation."""
    cmd = resolve(q)
    if not cmd:
        rprint("[yellow]I couldn't resolve that deterministically. Try a verb like open/make/move/find.[/yellow]")
        raise typer.Exit(code=1)
    why = explain(cmd)
    rprint(f"[bold]→ {cmd}[/bold]\n   {why}")
    if is_red_flag(cmd):
        rprint("[red]⚠ flagged: complex or potentially destructive. Review carefully.[/red]")
    if not yes:
        ans = input("Run this? [y/N] ").strip().lower()
        if ans != "y":
            rprint("[cyan]Cancelled.[/cyan]")
            raise typer.Exit(code=0)
    subprocess.run(cmd, shell=True, check=False)

@app.command(name="explain-cmd")
def explain_cli(q: str):
    """Explain the command that would be produced."""
    cmd = resolve(q)
    if not cmd:
        rprint("[yellow]No deterministic mapping found.[/yellow]")
        raise typer.Exit(code=1)
    rprint(explain(cmd))

if __name__ == "__main__":
    app()
