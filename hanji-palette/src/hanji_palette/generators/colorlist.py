"""Generate macOS colour lists (.clr) from the hanji palette.

A colour list is an NSKeyedArchiver archive whose top level holds the NSKeys and
NSColors arrays, with each colour stored in sRGB. Apple's colour picker shows the
lists in its palettes tab.
"""

import plistlib

from .terminal import _SRGB_ICC

_BACKGROUND_NAMES = [
    ("bg_deep", "Deep"),
    ("bg", ""),
    ("bg_dim", "Dim"),
    ("bg_alt", "Alt"),
    ("bg_hl", "Highlight"),
    ("bg_overlay", "Overlay"),
]

_INK_NAMES = [
    ("fg", "Ink"),
    ("fg_dim", "Ink Dim"),
    ("fg_subtle", "Ink Subtle"),
    ("fg_muted", "Ink Muted"),
]

_CORE_NAMES = [
    ("blue", "Blue"),
    ("red", "Red"),
    ("green", "Green"),
    ("orange", "Orange"),
    ("magenta", "Magenta"),
    ("cyan", "Cyan"),
    ("yellow", "Yellow"),
]

_CHART_NAMES = ["Chart Blue", "Chart Orange", "Chart Green", "Chart Red", "Chart Teal", "Chart Purple"]


def _colour_entries(palette: dict, theme: str) -> list[tuple[str, str]]:
    """Name and hex value for every colour in the list, in a fixed order."""
    t = palette[theme]
    prefix = "Paper" if theme == "light" else "Espresso"
    entries = []
    for role, suffix in _BACKGROUND_NAMES:
        name = prefix if role == "bg" else f"{prefix} {suffix}"
        entries.append((name, t[role]))
    entries += [(name, t[role]) for role, name in _INK_NAMES]
    entries += [(name, t[role]) for role, name in _CORE_NAMES]
    entries += list(zip(_CHART_NAMES, t["chart_bases"]))
    entries += [("Selection", t["selection"]), ("Comment", t["comment"])]
    return entries


def _components(hex_color: str) -> str:
    h = hex_color.lstrip("#")
    return " ".join(f"{int(h[i:i + 2], 16) / 255:.10f}" for i in (0, 2, 4))


def _xml_uids(value):
    """Write UIDs the way XML property lists do: as {"CF$UID": n} dictionaries."""
    if isinstance(value, plistlib.UID):
        return {"CF$UID": value.data}
    if isinstance(value, dict):
        return {k: _xml_uids(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_xml_uids(v) for v in value]
    return value


def generate_colorlist(palette: dict, theme: str) -> str:
    """Generate a colour list as an XML keyed archive."""
    objects = ["$null"]

    def add(obj) -> plistlib.UID:
        objects.append(obj)
        return plistlib.UID(len(objects) - 1)

    array_class = add({"$classname": "NSMutableArray", "$classes": ["NSMutableArray", "NSArray", "NSObject"]})
    color_class = add({"$classname": "NSColor", "$classes": ["NSColor", "NSObject"]})
    space_class = add({"$classname": "NSColorSpace", "$classes": ["NSColorSpace", "NSObject"]})
    icc = add(_SRGB_ICC)
    space = add({"$class": space_class, "NSICC": icc, "NSID": 7})

    entries = _colour_entries(palette, theme)
    key_refs = [add(name) for name, _ in entries]
    color_refs = []
    for _, hex_color in entries:
        rgb = _components(hex_color)
        color_refs.append(add({
            "$class": color_class,
            "NSColorSpace": 1,
            "NSComponents": f"{rgb} 1".encode("ascii"),
            "NSCustomColorSpace": space,
            "NSLinearExposure": b"1",
            "NSRGB": f"{rgb}\x00".encode("ascii"),
        }))

    keys = add({"$class": array_class, "NS.objects": key_refs})
    colors = add({"$class": array_class, "NS.objects": color_refs})
    archive = {
        "$archiver": "NSKeyedArchiver",
        "$objects": objects,
        "$top": {"NSKeys": keys, "NSColors": colors},
        "$version": 100000,
    }
    return plistlib.dumps(_xml_uids(archive), fmt=plistlib.FMT_XML).decode("utf-8")
