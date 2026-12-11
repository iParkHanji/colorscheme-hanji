import subprocess
import tempfile
from pathlib import Path


def test_capture_dry_run_single_tool():
    """Dry-run capture of a single tool writes its two tapes and no README."""
    with tempfile.TemporaryDirectory() as tmpdir:
        result = subprocess.run(
            ["uv", "run", "python", "-m", "hanji_palette", "capture",
             "bat", "--dry-run", "-o", tmpdir],
            capture_output=True, text=True,
            cwd=str(Path(__file__).resolve().parents[1]),
        )
        assert result.returncode == 0
        assert "Capturing bat" in result.stdout

        bat_dir = Path(tmpdir) / "bat-hanji"
        assert (bat_dir / "docs" / "capture-dark.tape").exists()
        assert (bat_dir / "docs" / "capture-light.tape").exists()
        assert not (bat_dir / "README.org").exists()
        assert not (bat_dir / "README.md").exists()


def test_capture_dry_run_phase():
    """Dry-run with --phase=vhs captures all terminal tools."""
    with tempfile.TemporaryDirectory() as tmpdir:
        result = subprocess.run(
            ["uv", "run", "python", "-m", "hanji_palette", "capture",
             "--phase", "vhs", "--dry-run", "-o", tmpdir],
            capture_output=True, text=True,
            cwd=str(Path(__file__).resolve().parents[1]),
        )
        assert result.returncode == 0

        # Check a few tools exist
        for tool in ["bat", "nvim", "lazygit"]:
            docs = Path(tmpdir) / f"{tool}-hanji" / "docs"
            assert docs.exists(), f"{tool} docs dir missing"
            assert (docs / "capture-dark.tape").exists()


def test_capture_dry_run_all():
    """Dry-run with --all captures VHS tools and skips browser/gui."""
    with tempfile.TemporaryDirectory() as tmpdir:
        result = subprocess.run(
            ["uv", "run", "python", "-m", "hanji_palette", "capture",
             "--all", "--dry-run", "-o", tmpdir],
            capture_output=True, text=True,
            cwd=str(Path(__file__).resolve().parents[1]),
        )
        assert result.returncode == 0
        assert "Skipping non-VHS" in result.stdout
