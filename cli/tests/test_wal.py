from universal_terminal.wal import append_event, checkpoint, load_ckpt
def test_wal_checkpoint_roundtrip(tmp_path):
    d = tmp_path / ".ut"
    d.mkdir()
    for i in range(3):
        append_event({"type": "approved_command", "nl": f"nl{i}", "cmd": f"cmd{i}", "cwd": str(tmp_path)}, base_dir=str(d))
    state = checkpoint(base_dir=str(d))
    assert "commands" in state and len(state["commands"]) == 3
    ck = load_ckpt(base_dir=str(d))
    assert ck["commands"][-1]["cmd"] == "cmd2"
