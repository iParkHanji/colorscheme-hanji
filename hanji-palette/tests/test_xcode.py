import plistlib
import shutil
import subprocess

import pytest

from hanji_palette.generators import generate_all
from hanji_palette.generators.xcode import generate_xcode
from hanji_palette.palette import get_semantic_colors, load_palette


def _hex(xcode_color: str) -> str:
    r, g, b, _a = (round(float(v) * 255) for v in xcode_color.split())
    return f"#{r:02X}{g:02X}{b:02X}"


def _load(palette, theme) -> dict:
    return plistlib.loads(generate_xcode(palette, theme).encode("utf-8"))


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_xcode_surface_colours_round_trip(theme):
    palette = load_palette()
    t = palette[theme]
    data = _load(palette, theme)
    assert _hex(data["DVTSourceTextBackground"]) == t["bg"]
    assert _hex(data["DVTSourceTextCurrentLineHighlightColor"]) == t["bg_dim"]
    assert _hex(data["DVTSourceTextSelectionColor"]) == t["selection"]
    assert _hex(data["DVTSourceTextInsertionPointColor"]) == t["cursor"]
    assert _hex(data["DVTConsoleDebuggerPromptTextColor"]) == t["blue"]


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_xcode_syntax_colours_match_semantic_roles(theme):
    palette = load_palette()
    sem = get_semantic_colors(palette, theme)
    syntax = _load(palette, theme)["DVTSourceTextSyntaxColors"]
    assert _hex(syntax["xcode.syntax.keyword"]) == sem["keyword"]
    assert _hex(syntax["xcode.syntax.string"]) == sem["string"]
    assert _hex(syntax["xcode.syntax.identifier.function"]) == sem["function"]
    assert _hex(syntax["xcode.syntax.identifier.type"]) == sem["type"]
    assert _hex(syntax["xcode.syntax.number"]) == sem["number"]
    assert _hex(syntax["xcode.syntax.comment"]) == sem["comment"]


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_xcode_syntax_fonts_cover_every_colour(theme):
    data = _load(load_palette(), theme)
    assert set(data["DVTSourceTextSyntaxFonts"]) == set(data["DVTSourceTextSyntaxColors"])
    assert data["DVTSourceTextSyntaxFonts"]["xcode.syntax.keyword"] == "SFMono-Semibold - 12.0"


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_xcode_output_is_byte_stable(theme):
    palette = load_palette()
    assert generate_xcode(palette, theme) == generate_xcode(palette, theme)


def test_generate_all_writes_xcode_themes(tmp_path):
    generate_all(load_palette(), tmp_path)
    for name in ("Hanji Light.xccolortheme", "Hanji Dark.xccolortheme"):
        text = (tmp_path / "xcode-hanji" / name).read_text()
        assert text.startswith("<?xml version=")


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_xcode_plist_lints(tmp_path, theme):
    if not shutil.which("plutil"):
        pytest.skip("plutil not installed")
    path = tmp_path / "theme.xccolortheme"
    path.write_text(generate_xcode(load_palette(), theme))
    result = subprocess.run(["plutil", "-lint", str(path)], capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr
