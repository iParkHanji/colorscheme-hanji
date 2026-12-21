"""The hand-written Engrave Faces presets must follow the current Hanji palette."""
import re
from pathlib import Path

import pytest

from hanji_palette.palette import get_semantic_colors, load_palette

ENGRAVE = Path(__file__).resolve().parents[2] / "engrave-faces" / "engrave-faces.el"

# Faces whose palette role is unambiguous; the rest (rainbow delimiters,
# doc strings, links, shadow) are styling choices, not palette roles.
FACE_ROLES = {
    "font-lock-comment-face": "comment",
    "font-lock-comment-delimiter-face": "comment",
    "font-lock-string-face": "string",
    "font-lock-keyword-face": "keyword",
    "font-lock-builtin-face": "builtin",
    "font-lock-preprocessor-face": "builtin",
    "font-lock-function-name-face": "function",
    "font-lock-variable-name-face": "variable",
    "font-lock-type-face": "type",
    "font-lock-constant-face": "constant",
    "highlight-numbers-number": "number",
    "highlight-quoted-quote": "keyword",
    "highlight-quoted-symbol": "constant",
    "success": "success",
    "warning": "warning",
    "error": "error",
    **{f"outline-{n}": f"heading{n}" for n in range(1, 9)},
}
ANSI = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]


def preset_faces(theme: str) -> dict[str, dict[str, str]]:
    """Map each face in the hanji-THEME preset to its :foreground/:background."""
    lines = ENGRAVE.read_text().splitlines()
    start = next(i for i, line in enumerate(lines) if line.strip() == f"(hanji-{theme} .")
    faces = {}
    for line in lines[start + 1:]:
        m = re.match(r"\s*\(+(\S+)\s+:short", line)
        if m:
            faces[m.group(1)] = {k: v.upper() for k, v in
                                 re.findall(r':(foreground|background) ?"(#[0-9A-Fa-f]{6})"', line)}
        if line.rstrip().endswith(")))"):
            break
    return faces


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_engrave_preset_roles_match_palette(theme):
    roles = get_semantic_colors(load_palette(), theme)
    faces = preset_faces(theme)
    wrong = {face: (faces[face].get("foreground"), roles[role].upper())
             for face, role in FACE_ROLES.items()
             if faces[face].get("foreground") != roles[role].upper()}
    assert not wrong, f"hanji-{theme} face: (preset, palette) {wrong}"


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_engrave_preset_surface_and_ansi_match_palette(theme):
    palette = load_palette()[theme]
    faces = preset_faces(theme)
    expected = {
        ("default", "foreground"): palette["fg"],
        ("default", "background"): palette["bg"],
        ("variable-pitch", "foreground"): palette["fg"],
        **{(f"ansi-color-{c}", "foreground"): palette["ansi"][c] for c in ANSI},
    }
    wrong = {key: (faces[key[0]].get(key[1]), want.upper())
             for key, want in expected.items() if faces[key[0]].get(key[1]) != want.upper()}
    assert not wrong, f"hanji-{theme} (face, attr): (preset, palette) {wrong}"


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_engrave_preset_faces_meet_wcag_aa(theme):
    """All syntax, doc, link, and outline faces pass WCAG AA on both bg and bg_dim."""
    from hanji_palette.validate import contrast_ratio

    palette = load_palette()[theme]
    faces = preset_faces(theme)
    checked = [
        *FACE_ROLES.keys(),
        "font-lock-doc-face",
        "font-lock-doc-markup-face",
        "link",
        "link-visited",
        "highlight",
        "shadow",
    ]
    low = {}
    for surf in ("bg", "bg_dim"):
        bg = palette[surf]
        for face in checked:
            fg = faces[face].get("foreground")
            if fg and contrast_ratio(fg, bg) < 4.5:
                low[(surf, face)] = (fg, bg, round(contrast_ratio(fg, bg), 2))
    assert not low, f"hanji-{theme} low contrast faces: {low}"
