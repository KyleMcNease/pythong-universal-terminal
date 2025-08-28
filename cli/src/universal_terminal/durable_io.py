from __future__ import annotations
import json, os, time, hashlib

def _fsync_dir(path: str) -> None:
    d = os.path.dirname(os.path.abspath(path)) or "."
    fd = os.open(d, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)

def atomic_write_bytes(path: str, data: bytes) -> None:
    tmp = path + ".tmp"
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
        os.fsync(fd)
    finally:
        os.close(fd)
    os.replace(tmp, path)
    _fsync_dir(path)
    checksum = hashlib.sha256(data).hexdigest()
    commit = path + ".commit"
    meta = {"checksum": checksum, "timestamp": int(time.time() * 1000), "size": len(data), "path": os.path.abspath(path)}
    fd2 = os.open(commit, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd2, json.dumps(meta, separators=(",", ":")).encode("utf-8"))
        os.fsync(fd2)
    finally:
        os.close(fd2)
    _fsync_dir(commit)

def atomic_write_text(path: str, text: str) -> None:
    atomic_write_bytes(path, text.encode("utf-8"))

def atomic_write_json(path: str, obj) -> None:
    data = json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=None, separators=(",", ":")).encode("utf-8")
    atomic_write_bytes(path, data)
