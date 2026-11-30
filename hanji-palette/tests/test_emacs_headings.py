"""The orange prose heading hierarchy stays independent of syntax colors."""
import pytest
from hanji_palette.palette import load_palette
from hanji_palette.generators.emacs import generate_emacs_theme
from hanji_palette.validate import contrast_ratio


@pytest.mark.parametrize("theme,colors", [
    ("light", ("#B74725", "#B74725", "#5C5852")),
    ("dark", ("#FEA413", "#D9B37A", "#B6B0AC")),
])
def test_emacs_prose_headings(theme, colors):
    palette = load_palette()
    output = generate_emacs_theme(palette, theme)
    for level, color in enumerate((colors[0], *colors, *([colors[2]] * 5))):
        assert f'(fg-heading-{level} "{color}")' in output
        assert contrast_ratio(color, palette[theme]["bg"]) >= 4.5
    assert '(constant yellow-warmer)' in output
    assert '(fnname cyan)' in output


def test_emacs_package_declares_modus_dependency():
    """modus-themes-generate-palette arrived in Modus Themes 5.2.0 (bundled with Emacs 31)."""
    from pathlib import Path
    root = Path(__file__).resolve().parents[2] / "emacs-hanji"
    header = (root / "hanji-themes.el").read_text().split(";;; Code:")[0]
    assert '(modus-themes "5.2.0")' in header
    assert "built-in since Emacs 28" not in header
    for theme in ("light", "dark"):
        first = generate_emacs_theme(load_palette(), theme).splitlines()[0]
        assert "derivative" not in first and "built on Modus Themes" in first


def test_emacs_package_defines_only_options_it_uses():
    """Every option, constant and helper in hanji-themes.el is read by live code."""
    import re
    from pathlib import Path
    root = Path(__file__).resolve().parents[2] / "emacs-hanji"

    def top_forms(text):
        code = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith(";"))
        return [f for f in re.split(r"\n(?=\()", code) if f.startswith("(")]

    package = top_forms((root / "hanji-themes.el").read_text())
    themes = [f for p in root.glob("hanji-*-theme.el") for f in top_forms(p.read_text())]
    pattern = r"^\((?:defcustom|defconst|defvar|defun) (\S+)"
    defs = {m.group(1): form for form in package if (m := re.match(pattern, form))}
    # Interactive commands are entry points for users, not helpers.
    live = {n for n, form in defs.items() if "(interactive" in form}
    dead = set()
    while True:
        new = {n for n in defs if n not in dead | live and not any(
            re.search(rf"(?<![\w-]){re.escape(n)}(?![\w-])", form)
            for form in [f for f in package if f is not defs[n] and
                         not any(f is defs[d] for d in dead)] + themes)}
        if not new:
            break
        dead |= new
    assert sorted(dead) == []


def test_emacs_files_carry_licence_lines():
    """Each Emacs Lisp file says who holds the copyright and which licence applies."""
    from pathlib import Path
    from hanji_palette.generators.emacs import generate_emacs_theme
    palette = load_palette()
    texts = [generate_emacs_theme(palette, m) for m in ("dark", "light")]
    root = Path(__file__).resolve().parents[2] / "emacs-hanji"
    texts += [(root / f).read_text() for f in ("hanji-themes.el", "tests/hanji-theme-test.el")]
    for text in texts:
        head = "\n".join(text.splitlines()[:8])
        assert ";; Copyright (C) 2026 Kay Park" in head
        assert ";; SPDX-License-Identifier: MIT" in head
