from pathlib import Path
import subprocess


def test_capture_help():
    """capture subcommand shows help."""
    result = subprocess.run(
        ["uv", "run", "python", "-m", "hanji_palette", "capture", "--help"],
        capture_output=True, text=True,
        cwd=str(Path(__file__).resolve().parents[1]),
    )
    assert result.returncode == 0
    assert "capture" in result.stdout.lower()
    assert "--phase" in result.stdout
    assert "--all" in result.stdout


def test_capture_unknown_tool():
    """capture with unknown tool exits with error."""
    result = subprocess.run(
        ["uv", "run", "python", "-m", "hanji_palette", "capture", "nonexistent"],
        capture_output=True, text=True,
        cwd=str(Path(__file__).resolve().parents[1]),
    )
    assert result.returncode != 0


def test_capture_dry_run_leaves_readmes_alone(tmp_path):
    """READMEs are hand-written docs; capture writes tapes only, even for every tool."""
    readme = tmp_path / "bat-hanji" / "README.md"
    readme.parent.mkdir()
    readme.write_text("hand-written\n")
    result = subprocess.run(
        ["uv", "run", "python", "-m", "hanji_palette", "capture", "--all", "--dry-run",
         "-o", str(tmp_path)],
        capture_output=True, text=True,
        cwd=str(Path(__file__).resolve().parents[1]),
    )
    assert result.returncode == 0, result.stderr
    assert readme.read_text() == "hand-written\n"
    assert not list(tmp_path.glob("*/README.org"))
