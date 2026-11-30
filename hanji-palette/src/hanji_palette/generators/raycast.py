"""Generate Raycast theme from the hanji palette."""

import json


def generate_raycast(palette: dict, theme: str) -> str:
    """Generate a Raycast theme JSON for the given theme."""
    t = palette[theme]
    name = "Dark" if theme == "dark" else "Light"
    appearance = "dark" if theme == "dark" else "light"

    # Field names and colour order follow Raycast's theme format
    # (raycast/ray-so, app/(navigation)/themes/lib/theme.ts).
    theme_data = {
        "name": f"Hanji {name}",
        "author": "Kay Park",
        "authorUsername": "kay park",
        "version": "1",
        "appearance": appearance,
        "colors": {
            "background": t["bg"],
            "backgroundSecondary": t["bg_alt"],
            "text": t["fg"],
            "selection": t["bg_hl"],
            "loader": t["blue"],
            "red": t["red"],
            "orange": t["orange"],
            "yellow": t["yellow"],
            "green": t["green"],
            "blue": t["blue"],
            "purple": t["magenta"],
            "magenta": t["magenta_bright"],
        },
    }
    return json.dumps(theme_data, indent=2) + "\n"
