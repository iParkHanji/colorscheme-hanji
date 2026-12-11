import plistlib
import shutil
import subprocess

import pytest

from hanji_palette.generators import generate_all
from hanji_palette.generators.terminal import generate_terminal
from hanji_palette.palette import load_palette

ANSI_KEYS = [
    "ANSIBlackColor", "ANSIRedColor", "ANSIGreenColor", "ANSIYellowColor",
    "ANSIBlueColor", "ANSIMagentaColor", "ANSICyanColor", "ANSIWhiteColor",
    "ANSIBrightBlackColor", "ANSIBrightRedColor", "ANSIBrightGreenColor",
    "ANSIBrightYellowColor", "ANSIBrightBlueColor", "ANSIBrightMagentaColor",
    "ANSIBrightCyanColor", "ANSIBrightWhiteColor",
]

SWIFT_CHECK = """
import AppKit
let path = CommandLine.arguments[1]
let d = NSDictionary(contentsOfFile: path)!
for key in CommandLine.arguments.dropFirst(2) {
    let data = d[key] as! Data
    let c = try! NSKeyedUnarchiver.unarchivedObject(ofClass: NSColor.self, from: data)!
    let s = c.usingColorSpace(.sRGB)!
    let rgb = [s.redComponent, s.greenComponent, s.blueComponent].map { Int(($0 * 255).rounded()) }
    print(key, String(format: "#%02X%02X%02X", rgb[0], rgb[1], rgb[2]))
}
"""


def _colour_hex(archive: bytes) -> str:
    """Hex value of a colour archive written by the generator (sRGB, NSComponents)."""
    objects = plistlib.loads(archive)["$objects"]
    comps = objects[1]["NSComponents"].decode("ascii").split()
    return "#" + "".join(f"{round(float(v) * 255):02X}" for v in comps[:3])


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_terminal_profile_has_every_colour_and_font(theme):
    data = plistlib.loads(generate_terminal(load_palette(), theme).encode("utf-8"))
    for key in ANSI_KEYS + ["BackgroundColor", "TextColor", "TextBoldColor", "CursorColor", "SelectionColor", "Font"]:
        assert key in data, key
    assert data["type"] == "Window Settings"
    assert data["name"] == f"Hanji {'Dark' if theme == 'dark' else 'Light'}"


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_terminal_colours_match_palette(theme):
    palette = load_palette()
    t = palette[theme]
    data = plistlib.loads(generate_terminal(palette, theme).encode("utf-8"))
    assert _colour_hex(data["BackgroundColor"]) == t["bg"]
    assert _colour_hex(data["TextColor"]) == t["fg"]
    assert _colour_hex(data["CursorColor"]) == t["cursor"]
    assert _colour_hex(data["SelectionColor"]) == t["selection"]
    assert _colour_hex(data["ANSIBrightBlueColor"]) == t["ansi"]["bright_blue"]


def test_terminal_font_is_sf_mono():
    data = plistlib.loads(generate_terminal(load_palette(), "dark").encode("utf-8"))
    objects = plistlib.loads(data["Font"])["$objects"]
    assert objects[2] == "SFMonoTerminal-Regular"
    assert objects[1]["NSSize"] == 12.0


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_terminal_output_is_byte_stable(theme):
    palette = load_palette()
    assert generate_terminal(palette, theme) == generate_terminal(palette, theme)


def test_generate_all_writes_terminal_profiles(tmp_path):
    generate_all(load_palette(), tmp_path)
    for name in ("Hanji Light.terminal", "Hanji Dark.terminal"):
        text = (tmp_path / "terminal-hanji" / name).read_text()
        assert text.startswith("<?xml version=")


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_terminal_profile_lints(tmp_path, theme):
    if not shutil.which("plutil"):
        pytest.skip("plutil not installed")
    path = tmp_path / "profile.terminal"
    path.write_text(generate_terminal(load_palette(), theme))
    result = subprocess.run(["plutil", "-lint", str(path)], capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_terminal_colours_decode_to_palette_in_appkit(tmp_path, theme):
    """Terminal's own decoder (NSKeyedUnarchiver) reads each colour back as the palette's sRGB hex."""
    if not shutil.which("swift"):
        pytest.skip("swift not installed")
    palette = load_palette()
    profile = tmp_path / "profile.terminal"
    profile.write_text(generate_terminal(palette, theme))
    script = tmp_path / "check.swift"
    script.write_text(SWIFT_CHECK)
    keys = ANSI_KEYS + ["BackgroundColor", "TextColor", "CursorColor", "SelectionColor"]
    result = subprocess.run(["swift", str(script), str(profile), *keys],
                            capture_output=True, text=True, timeout=300)
    assert result.returncode == 0, result.stderr
    decoded = dict(line.split(" ", 1) for line in result.stdout.split("\n") if line.strip())

    t = palette[theme]
    expected = {key: t["ansi"][color] for color, key in zip(
        ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white",
         "bright_black", "bright_red", "bright_green", "bright_yellow", "bright_blue",
         "bright_magenta", "bright_cyan", "bright_white"], ANSI_KEYS)}
    expected.update({"BackgroundColor": t["bg"], "TextColor": t["fg"],
                     "CursorColor": t["cursor"], "SelectionColor": t["selection"]})
    assert decoded == expected
