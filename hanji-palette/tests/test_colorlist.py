import plistlib
import shutil
import subprocess

import pytest

from hanji_palette.generators import generate_all
from hanji_palette.generators.colorlist import _colour_entries, generate_colorlist
from hanji_palette.palette import load_palette

SWIFT_CHECK = """
import AppKit
let list = NSColorList(name: "check", fromFile: CommandLine.arguments[1])!
for key in list.allKeys {
    let c = list.color(withKey: key)!.usingColorSpace(.sRGB)!
    let hex = [c.redComponent, c.greenComponent, c.blueComponent]
        .map { String(format: "%02X", Int(($0 * 255).rounded())) }.joined()
    print(key + "\\t#" + hex)
}
"""


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_colorlist_has_the_designed_colours(theme):
    entries = _colour_entries(load_palette(), theme)
    names = [name for name, _ in entries]
    assert len(names) == 25
    assert len(set(names)) == len(names)
    assert names[0] == ("Paper Deep" if theme == "light" else "Espresso Deep")
    assert names[1] == ("Paper" if theme == "light" else "Espresso")
    assert "Ink" in names and "Ink Dim" in names
    assert names[-2:] == ["Selection", "Comment"]


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_colorlist_is_xml_keyed_archive(theme):
    archive = plistlib.loads(generate_colorlist(load_palette(), theme).encode("utf-8"))
    assert archive["$archiver"] == "NSKeyedArchiver"
    assert set(archive["$top"]) == {"NSKeys", "NSColors"}


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_colorlist_output_is_byte_stable(theme):
    palette = load_palette()
    assert generate_colorlist(palette, theme) == generate_colorlist(palette, theme)


def test_generate_all_writes_colour_lists(tmp_path):
    generate_all(load_palette(), tmp_path)
    for name in ("Hanji Light.clr", "Hanji Dark.clr"):
        text = (tmp_path / "colorlist-hanji" / name).read_text()
        assert text.startswith("<?xml version=")


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_colorlist_lints(tmp_path, theme):
    if not shutil.which("plutil"):
        pytest.skip("plutil not installed")
    path = tmp_path / "list.clr"
    path.write_text(generate_colorlist(load_palette(), theme))
    result = subprocess.run(["plutil", "-lint", str(path)], capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_colorlist_reads_back_in_appkit(tmp_path, theme):
    """NSColorList reads each file back with the palette's names and sRGB hex values."""
    if not shutil.which("swift"):
        pytest.skip("swift not installed")
    palette = load_palette()
    clr = tmp_path / "list.clr"
    clr.write_text(generate_colorlist(palette, theme))
    script = tmp_path / "check.swift"
    script.write_text(SWIFT_CHECK)
    result = subprocess.run(["swift", str(script), str(clr)], capture_output=True, text=True, timeout=300)
    assert result.returncode == 0, result.stderr
    decoded = dict(line.split("\t") for line in result.stdout.splitlines() if "\t" in line)
    expected = {name: f"#{hex_color.lstrip('#').upper()}" for name, hex_color in _colour_entries(palette, theme)}
    assert decoded == expected
