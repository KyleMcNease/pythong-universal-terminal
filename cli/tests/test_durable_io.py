from universal_terminal.durable_io import atomic_write_text
import json, hashlib

def test_atomic_write_creates_commit(tmp_path):
    path = tmp_path / "out.txt"
    data = "hello world"
    atomic_write_text(str(path), data)
    commit = path.with_suffix(path.suffix + ".commit")
    assert path.exists() and commit.exists()
    meta = json.loads(commit.read_text())
    chk = hashlib.sha256(data.encode("utf-8")).hexdigest()
    assert meta["checksum"] == chk
