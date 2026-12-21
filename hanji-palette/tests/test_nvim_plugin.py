"""Runs nvim-hanji's own headless checks when Neovim is installed."""
import os
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]


def test_nvim_compile_cache_follows_options(tmp_path):
    if not shutil.which("nvim"):
        pytest.skip("nvim not installed")
    env = {**os.environ, "XDG_STATE_HOME": str(tmp_path)}
    r = subprocess.run(["nvim", "--headless", "--clean", "-l", "nvim-hanji/tests/compile-cache.lua"],
                       cwd=ROOT, env=env, capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    assert "PASS compile-cache" in r.stdout


def test_nvim_highlight_groups_meet_wcag_aa():
    if not shutil.which("nvim"):
        pytest.skip("nvim not installed")
    r = subprocess.run(["nvim", "--headless", "--clean", "-l", "nvim-hanji/tests/contrast.lua"],
                       cwd=ROOT, capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    assert "PASS contrast" in r.stdout
