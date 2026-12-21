"""The Emacs package, hanji-themes, and the package checks MELPA runs (package-lint).

The package lives in its own repository, emacs-hanji. `generate` writes the two
theme files into a checkout of it next to this repository; hanji-themes.el and
the test there are hand-written. Checks that read that checkout skip without it.
"""
import re
from pathlib import Path

import pytest

from hanji_palette.generators.emacs import generate_emacs_theme
from hanji_palette.palette import load_palette

EMACS = Path(__file__).resolve().parents[3] / "emacs-hanji"
needs_checkout = pytest.mark.skipif(not (EMACS / "hanji-themes.el").exists(),
                                    reason=f"no emacs-hanji checkout at {EMACS}")
URL = ";; URL: https://github.com/iParkHanji/emacs-hanji\n"
DEFS = r"^\((?:defvar|defcustom|defconst|defun|defgroup) (\S+)"


def _themes():
    palette = load_palette()
    return [pytest.param(m, generate_emacs_theme(palette, m), id=m) for m in ("dark", "light")]


def _package():
    return (EMACS / "hanji-themes.el").read_text()


@pytest.mark.parametrize("theme,text", _themes())
def test_emacs_theme_files_pass_package_lint_rules(theme, text):
    """Prefixed names, a provide form, and the package URL in every theme file."""
    names = re.findall(DEFS, text, re.M)
    assert names
    assert [n for n in names if not n.startswith("hanji-themes")] == []
    assert f"(provide 'hanji-{theme}-theme)" in text
    assert URL in text


@needs_checkout
def test_emacs_package_file_passes_package_lint_rules():
    text = _package()
    names = re.findall(DEFS, text, re.M)
    assert names
    assert [n for n in names if not n.startswith("hanji-themes")] == []
    assert URL in text
    summary = text.splitlines()[0].split("---", 1)[1].split("-*-", 1)[0]
    assert "Emacs" not in summary  # package-lint: redundant in an Emacs package summary


@needs_checkout
@pytest.mark.parametrize("theme,text", _themes())
def test_emacs_checkout_holds_the_generated_themes(theme, text):
    """The committed theme files are the generator's output; run `manage.sh generate` after a change."""
    assert (EMACS / f"hanji-{theme}-theme.el").read_text() == text


@needs_checkout
def test_emacs_package_declares_modus_dependency():
    """modus-themes-generate-palette arrived in Modus Themes 5.2.0 (bundled with Emacs 31)."""
    header = _package().split(";;; Code:")[0]
    assert '(modus-themes "5.2.0")' in header
    assert "built-in since Emacs 28" not in header
    for _, text in (p.values for p in _themes()):
        first = text.splitlines()[0]
        assert "derivative" not in first and "built on Modus Themes" in first


@needs_checkout
def test_emacs_package_defines_only_options_it_uses():
    """Every option, constant and helper in hanji-themes.el is read by live code."""
    def top_forms(text):
        code = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith(";"))
        return [f for f in re.split(r"\n(?=\()", code) if f.startswith("(")]

    package = top_forms(_package())
    themes = [f for p in EMACS.glob("hanji-*-theme.el") for f in top_forms(p.read_text())]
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


@needs_checkout
def test_emacs_files_carry_licence_lines():
    """Each Emacs Lisp file says who holds the copyright and which licence applies."""
    texts = [text for _, text in (p.values for p in _themes())]
    texts += [_package(), (EMACS / "tests" / "hanji-theme-test.el").read_text()]
    for text in texts:
        head = "\n".join(text.splitlines()[:8])
        assert ";; Copyright (C) 2026 Kay Park" in head
        assert ";; SPDX-License-Identifier: MIT" in head


@needs_checkout
def test_emacs_checkout_never_says_brand():
    """The source colours are called dyes in the Emacs repository too."""
    hits = [str(f.relative_to(EMACS)) for f in EMACS.rglob("*")
            if f.is_file() and ".git" not in f.parts
            and re.search(r"(?<![a-z])brand", f.read_text(errors="ignore"), re.I)]
    assert hits == []


@pytest.mark.parametrize("theme,text", _themes())
def test_emacs_syntax_overrides_pass_aa_on_bg_and_hl_line(theme, text):
    """Every syntax & paren-match override in both dark and light Emacs themes passes AA."""
    from hanji_palette.validate import contrast_ratio

    defs = dict(re.findall(r'\(([a-z0-9-]+)\s+"(#[0-9A-Fa-f]{6})"\)', text))
    overrides = dict(re.findall(r'^\s+\(([a-z0-9-]+)\s+([a-z0-9-]+)\)\s*$', text, re.M))
    bg, hl = defs["bg-main"], defs["bg-hl-line"]
    for role in ("keyword", "builtin", "fnname", "string", "type", "constant",
                 "variable", "comment", "docstring", "docmarkup", "err", "warning", "info"):
        fg = defs[overrides[role]]
        for surf_name, surf in (("bg-main", bg), ("bg-hl-line", hl)):
            ratio = contrast_ratio(fg, surf)
            assert ratio >= 4.5, (theme, role, overrides[role], fg, surf_name, surf, round(ratio, 2))
    paren_fg = defs[overrides["fg-paren-match"]]
    paren_bg = defs["bg-paren-match"]
    assert contrast_ratio(paren_fg, paren_bg) >= 4.5, (theme, paren_fg, paren_bg)
