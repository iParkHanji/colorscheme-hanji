"""Generate an Office theme-colours file (Design > Variants > Colors) from the hanji palette.

The file sets colours only. Fonts and effects stay as they are in each document.
"""

_SLOTS = ["dk1", "lt1", "dk2", "lt2", "accent1", "accent2", "accent3",
          "accent4", "accent5", "accent6", "hlink", "folHlink"]


def generate_office(palette: dict) -> str:
    """Generate the Hanji theme-colours XML (light palette; Office swaps slides to dark)."""
    t = palette["light"]
    values = {
        "dk1": t["fg"],
        "lt1": t["bg"],
        "dk2": t["fg_dim"],
        "lt2": t["bg_dim"],
        **{f"accent{i + 1}": colour for i, colour in enumerate(t["chart_bases"])},
        "hlink": t["blue"],
        "folHlink": t["magenta"],
    }
    slots = "".join(f"<a:{slot}><a:srgbClr val=\"{values[slot].lstrip('#')}\"/></a:{slot}>" for slot in _SLOTS)
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<a:clrScheme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="Hanji">'
        f"{slots}"
        "</a:clrScheme>\n"
    )
