
from universal_terminal.intents import resolve
def test_make_folder_render():
    cmd = resolve("make folder sandbox/alpha")
    assert cmd and cmd.startswith("mkdir -p ")
