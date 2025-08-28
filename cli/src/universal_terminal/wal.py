from __future__ import annotations
import json, os, time
from typing import Any, Dict, Iterable
from .durable_io import atomic_write_json

DEFAULT_DIR = os.path.join(os.path.expanduser("~"), ".ut")
WAL_FILE = "journal.wal.jsonl"
CKPT_FILE = "journal.ckpt.json"

def _ensure_dir(d: str) -> None:
    os.makedirs(d, exist_ok=True)

def _now_ms() -> int:
    return int(time.time() * 1000)

def append_event(event: Dict[str, Any], base_dir: str = DEFAULT_DIR) -> None:
    _ensure_dir(base_dir)
    wal = os.path.join(base_dir, WAL_FILE)
    line = json.dumps({"ts": _now_ms(), **event}, separators=(",", ":")) + "\n"
    fd = os.open(wal, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644)
    try:
        os.write(fd, line.encode("utf-8"))
        os.fsync(fd)
    finally:
        os.close(fd)

def reduce_events(events: Iterable[Dict[str, Any]], seed: Dict[str, Any]) -> Dict[str, Any]:
    state = dict(seed)
    log = list(state.get("commands", []))
    for e in events:
        if e.get("type") == "approved_command":
            log.append({
                "ts": e.get("ts"),
                "nl": e.get("nl"),
                "cmd": e.get("cmd"),
                "cwd": e.get("cwd"),
            })
    state["commands"] = log
    state["last_ts"] = log[-1]["ts"] if log else state.get("last_ts")
    return state

def load_wal(base_dir: str = DEFAULT_DIR):
    wal = os.path.join(base_dir, WAL_FILE)
    if not os.path.exists(wal):
        return []
    with open(wal, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                continue

def load_ckpt(base_dir: str = DEFAULT_DIR) -> Dict[str, Any]:
    ckpt = os.path.join(base_dir, CKPT_FILE)
    if not os.path.exists(ckpt):
        return {"commands": [], "last_ts": None}
    with open(ckpt, "r", encoding="utf-8") as f:
        return json.load(f)

def checkpoint(base_dir: str = DEFAULT_DIR) -> Dict[str, Any]:
    events = list(load_wal(base_dir))
    new_state = reduce_events(events, seed={"commands": [], "last_ts": None})
    atomic_write_json(os.path.join(base_dir, CKPT_FILE), new_state)
    return new_state
