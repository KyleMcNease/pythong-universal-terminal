
from __future__ import annotations
import os, re, shlex, platform
from typing import Callable, Optional, List, Tuple

Renderer = Callable[[re.Match], str]

INTENTS: List[Tuple[re.Pattern[str], Renderer]] = [
    # open/view
    (re.compile(r"^\s*(open|view)\s+(.+)$", re.I),
     lambda m: f"{'open' if platform.system()=='Darwin' else 'xdg-open' if os.name=='posix' else 'start'} {shlex.quote(m.group(2))}"),
    # create folder
    (re.compile(r"^\s*(make|create)\s+(folder|directory)\s+(.+)$", re.I),
     lambda m: f"mkdir -p {shlex.quote(m.group(3))}"),
    # list contents
    (re.compile(r"^\s*(list|show)\s+(files|contents)\s*$", re.I),
     lambda m: "ls -lah" if os.name=='posix' else "dir"),
    # move
    (re.compile(r"^\s*move\s+(.+?)\s+to\s+(.+)$", re.I),
     lambda m: f"mv {shlex.quote(m.group(1))} {shlex.quote(m.group(2))}"),
    # copy
    (re.compile(r"^\s*copy\s+(.+?)\s+to\s+(.+)$", re.I),
     lambda m: f"cp -R {shlex.quote(m.group(1))} {shlex.quote(m.group(2))}"),
    # find by name
    (re.compile(r"^\s*(find|locate)\s+file\s+named\s+(.+)$", re.I),
     lambda m: f"find . -type f -name {shlex.quote(m.group(2))}"),
]

def resolve(query: str) -> Optional[str]:
    for pat, render in INTENTS:
        m = pat.match(query)
        if m:
            return render(m)
    return None
