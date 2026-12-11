import xml.etree.ElementTree as ET

from hanji_palette.generators import generate_all
from hanji_palette.generators.office import generate_office
from hanji_palette.palette import load_palette

A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
SLOTS = ["dk1", "lt1", "dk2", "lt2", "accent1", "accent2", "accent3",
         "accent4", "accent5", "accent6", "hlink", "folHlink"]


def _scheme(palette=None):
    root = ET.fromstring(generate_office(palette or load_palette()).encode("utf-8"))
    return root


def test_office_theme_is_well_formed_with_all_twelve_slots_in_order():
    root = _scheme()
    assert root.tag == f"{A}clrScheme"
    assert root.get("name") == "Hanji"
    assert [child.tag for child in root] == [f"{A}{slot}" for slot in SLOTS]


def test_office_theme_values_match_light_palette():
    palette = load_palette()
    t = palette["light"]
    values = {child.tag[len(A):]: child[0].get("val") for child in _scheme(palette)}
    assert values["dk1"] == t["fg"].lstrip("#")
    assert values["lt1"] == t["bg"].lstrip("#")
    assert values["hlink"] == t["blue"].lstrip("#")
    assert values["folHlink"] == t["magenta"].lstrip("#")


def test_office_accents_are_the_chart_colours_in_palette_order():
    palette = load_palette()
    values = [child[0].get("val") for child in _scheme(palette) if child.tag.startswith(f"{A}accent")]
    assert values == [c.lstrip("#") for c in palette["light"]["chart_bases"]]
    assert values == ["23438E", "C25609", "017939", "C4181F", "2D7A82", "873D8E"]


def test_office_output_is_byte_stable():
    palette = load_palette()
    assert generate_office(palette) == generate_office(palette)


def test_generate_all_writes_office_theme(tmp_path):
    generate_all(load_palette(), tmp_path)
    text = (tmp_path / "office-hanji" / "Hanji.xml").read_text()
    assert text.startswith("<?xml version=")
    assert 'name="Hanji"' in text
