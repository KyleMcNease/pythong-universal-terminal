
from __future__ import annotations
from typing import Set

ALLOWLIST: Set[str] = {
    "open", "xdg-open", "start", "mkdir", "ls", "dir", "mv", "cp", "find", "zip", "unzip",
    "rg", "grep", "du", "chmod", "chown", "git", "docker", "python", "node", "code"
}

RED_FLAGS: tuple[str, ...] = (
    ";", "&&", "|", " sudo ", " rm -rf ", " mkfs", " dd ", " chmod 777", " chown -R",
    " curl|sh", " wget|sh", ":(){"
)

def is_red_flag(cmd: str) -> bool:
    s = f" {cmd} "
    return any(tok in s for tok in RED_FLAGS)
