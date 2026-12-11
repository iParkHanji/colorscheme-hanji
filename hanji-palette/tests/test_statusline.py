"""cc-statusline-hanji/statusline.sh: the Claude Code status line script."""
import shutil
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "cc-statusline-hanji" / "statusline.sh"


def run(payload: str, cwd: Path) -> str:
    if not shutil.which("jq"):
        pytest.skip("jq not installed")
    return subprocess.run(["bash", str(SCRIPT)], input=payload, capture_output=True,
                          text=True, cwd=cwd, check=True).stdout


def test_no_directory_in_input_shows_no_branch(tmp_path):
    """Without a directory the script must not report the branch of wherever it happens to run."""
    subprocess.run(["git", "init", "-q", "-b", "somebranch", str(tmp_path)], check=True)
    out = run('{"model": {"display_name": "Model"}}', tmp_path)
    assert "somebranch" not in out
    assert "Model" in out


def test_directory_in_input_shows_its_branch(tmp_path):
    subprocess.run(["git", "init", "-q", "-b", "somebranch", str(tmp_path)], check=True)
    out = run(f'{{"workspace": {{"current_dir": "{tmp_path}"}}, "model": {{"display_name": "M"}}}}', Path("/"))
    assert "somebranch" in out
