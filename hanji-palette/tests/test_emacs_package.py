"""emacs-hanji passes the package checks MELPA runs (package-lint)."""
import re
from pathlib import Path

import pytest

from hanji_palette.generators.emacs import generate_emacs_theme
from hanji_palette.palette import load_palette

ROOT = Path(__file__).resolve().parents[2] / "emacs-hanji"


def _texts():
    palette = load_palette()
    yield pytest.param((ROOT / "hanji-themes.el").read_text(), id="hanji-themes.el")
    for theme in ("dark", "light"):
        yield pytest.param(generate_emacs_theme(palette, theme), id=f"hanji-{theme}-theme.el")


@pytest.mark.parametrize("text", list(_texts()))
def test_emacs_definitions_use_package_prefix(text):
    """Every name a file defines starts with the package name, hanji-themes."""
    names = re.findall(r"^\((?:defvar|defcustom|defconst|defun|defgroup) (\S+)", text, re.M)
    assert names
    assert [n for n in names if not n.startswith("hanji-themes")] == []


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_emacs_theme_file_provides_its_feature(theme):
    """package-lint wants a provide form in every file of the package, theme files included."""
    text = generate_emacs_theme(load_palette(), theme)
    assert f"(provide 'hanji-{theme}-theme)" in text


def test_emacs_package_summary_does_not_repeat_emacs():
    """package-lint: naming Emacs in an Emacs package summary is redundant."""
    first = (ROOT / "hanji-themes.el").read_text().splitlines()[0]
    summary = first.split("---", 1)[1].split("-*-", 1)[0]
    assert "Emacs" not in summary


@pytest.mark.parametrize("text", list(_texts()))
def test_emacs_files_point_at_the_package_repository(text):
    """Package archives build from iParkHanji/emacs-hanji, so each file's URL header names it."""
    assert ";; URL: https://github.com/iParkHanji/emacs-hanji\n" in text
