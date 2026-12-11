import json
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET

import pytest

from hanji_palette.generators import generate_all
from hanji_palette.generators.blender import _RGB, _entries, _LISTS, generate_blender
from hanji_palette.palette import load_palette

BLENDER_CHECK = """
import bpy, json, sys
argv = sys.argv[sys.argv.index("--") + 1:]
preset, out = argv[0], argv[1]
SKIP = {"rna_type", "bl_rna"}

def walk(obj, chain, rows):
    for prop in obj.bl_rna.properties:
        pid = prop.identifier
        if pid in SKIP:
            continue
        try:
            val = getattr(obj, pid)
        except Exception:
            continue
        if prop.type == 'POINTER' and val is not None and hasattr(val, "bl_rna"):
            walk(val, chain + [pid], rows)
        elif prop.type == 'COLLECTION':
            for i, item in enumerate(val):
                walk(item, chain + [f"{pid}[{i}]"], rows)
        elif prop.subtype == 'COLOR_GAMMA':
            rows.append(["/".join(chain), pid, [round(x, 6) for x in val]])

theme = bpy.context.preferences.themes[0]
before, after = [], []
walk(theme, ["Theme"], before)
bpy.ops.script.execute_preset(filepath=preset, menu_idname="USERPREF_MT_interface_theme_presets")
walk(bpy.context.preferences.themes[0], ["Theme"], after)
json.dump({"before": before, "after": after}, open(out, "w"))
"""

WARNINGS = ("not found", "Size Mismatch", "skipping", "None found", "Error")


def _blender_rows(tmp_path, preset):
    if not shutil.which("blender"):
        pytest.skip("blender not installed")
    script = tmp_path / "check.py"
    script.write_text(BLENDER_CHECK)
    out = tmp_path / "rows.json"
    result = subprocess.run(
        ["blender", "--background", "--factory-startup", "--python", str(script), "--", str(preset), str(out)],
        capture_output=True, text=True, timeout=600,
    )
    assert result.returncode == 0, result.stderr[-2000:]
    for word in WARNINGS:
        assert word not in result.stdout, result.stdout
    return json.loads(out.read_text())


def _hex_components(value: str) -> list[float]:
    h = value.lstrip("#")
    return [int(h[i:i + 2], 16) / 255 for i in range(0, len(h), 2)]


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_blender_preset_has_every_colour_once(theme):
    root = ET.fromstring(generate_blender(load_palette(), theme))
    assert root.tag == "bpy"
    assert root.find("Theme") is not None and root.find("ThemeStyle") is not None
    colours = re.findall(r'\w+="#[0-9a-f]{6}(?:ff)?"', generate_blender(load_palette(), theme))
    assert len(colours) == 534


def test_blender_role_table_covers_the_non_bone_attributes():
    entries = _entries()
    attributes = [attr for _, roles in entries for attr in roles]
    assert len(attributes) == 517
    assert len(attributes) + sum(len(vals) for _, _, vals in _LISTS) == 534


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_blender_colour_lengths_match_blender_struct_types(theme):
    root = ET.fromstring(generate_blender(load_palette(), theme))
    for element in root.iter():
        if element.tag not in _RGB:
            continue
        for attr, value in element.attrib.items():
            if attr == "color":
                continue
            expected = 7 if attr in _RGB[element.tag] else 9
            assert len(value) == expected, (element.tag, attr, value)


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_blender_output_is_byte_stable(theme):
    palette = load_palette()
    assert generate_blender(palette, theme) == generate_blender(palette, theme)


def test_generate_all_writes_blender_presets(tmp_path):
    generate_all(load_palette(), tmp_path)
    for name in ("Hanji_Light.xml", "Hanji_Dark.xml"):
        text = (tmp_path / "blender-hanji" / name).read_text()
        assert text.startswith("<bpy>")


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_blender_loads_preset_with_palette_values(tmp_path, theme):
    palette = load_palette()
    preset = tmp_path / f"Hanji_{theme}.xml"
    preset.write_text(generate_blender(palette, theme))
    rows = _blender_rows(tmp_path, preset)
    t = palette[theme]

    expected = {}
    for chain, roles in _entries():
        path = "/".join(["Theme"] + [elem for elem, _ in chain])
        struct = chain[-1][1]
        for attr, role in roles.items():
            comps = _hex_components(t[role])
            if attr not in _RGB.get(struct, set()):
                comps.append(1.0)
            expected[(path, attr)] = comps
    for elem, _, values in _LISTS:
        for index, role in enumerate(values):
            expected[(f"Theme/{elem}[{index}]", "color")] = _hex_components(t[role])

    after = {(path, attr): value for path, attr, value in rows["after"]}
    before = {(path, attr): value for path, attr, value in rows["before"]}
    for key, comps in expected.items():
        got = after[key]
        assert all(abs(a - b) < 1e-5 for a, b in zip(got, comps)), (key, got, comps)

    unchanged_default = [key for key in expected if after[key] == before[key]]
    assert unchanged_default == [], unchanged_default[:10]

    bone = [key for key in after if key[0].startswith("Theme/bone_color_sets")]
    assert bone and all(after[key] == before[key] for key in bone)
