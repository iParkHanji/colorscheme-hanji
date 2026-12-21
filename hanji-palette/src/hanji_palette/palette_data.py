"""Canonical palette definition — single source of truth.

Every hex value is WCAG-validated and pinned. Only computed sections
(chart, border_subtle, bg_glass, motion) derive values at import time.
"""

from .colors import chart_series, rgba

# ── Dyes ───────────────────────────────────────────────────
# The fixed source colours every light and dark theme is mixed from.
_dye = {
    "blue": "#23438E",
    "orange": "#FEA413",
    "red": "#D4252C",
    "green": "#43AD49",
    "gray": "#A5A8AF",
    "light_gray": "#E7E6E6",
    "dark": "#1E1C1A",
    "dark_gray": "#44546A",
}

# ── Dark Theme ──────────────────────────────────────────────
_dark = {
    # Background ramp (6 steps: deep -> surface -> overlay)
    "bg_deep": "#161412",
    "bg": "#1E1C1A",
    "bg_dim": "#262422",
    "bg_alt": "#2E2C2A",
    "bg_hl": "#3E3A38",
    "bg_overlay": "#504848",
    # Foreground ramp (4 steps: main -> dim -> subtle -> muted)
    "fg": "#DCD8D4",
    "fg_dim": "#B6B0AC",
    "fg_subtle": "#8A9199",
    "fg_muted": "#787068",
    # Core colors
    "blue": "#5C8CFF",
    "blue_dim": "#23438E",
    "blue_bright": "#6B8AD8",
    "red": "#FF5C5C",
    "red_dim": "#A81E23",
    "red_bright": "#FF7A7E",
    "green": "#3DDC84",
    "green_dim": "#348A3A",
    "green_bright": "#6BCF70",
    "orange": "#FEA413",
    "orange_dim": "#CC8410",
    "orange_bright": "#FFBD4A",
    # Extended colors
    "magenta": "#B080D0",
    "magenta_dim": "#7A4FA0",
    "magenta_bright": "#BB8EDA",
    "cyan": "#3A9BA5",
    "cyan_dim": "#2D7A82",
    "cyan_bright": "#5CBDC7",
    "yellow": "#E8C55A",
    "yellow_dim": "#C9A63E",
    "yellow_bright": "#F5DA7F",
    # Utility
    "cursor": "#DCD8D4",
    "selection": "#2E4C7A",
    "border": "#3E3A38",
    "comment": "#968D84",
    # ANSI 16
    "ansi": {
        "black": "#161412",
        "red": "#FF5C5C",
        "green": "#3DDC84",
        "yellow": "#FEA413",
        "blue": "#5C8CFF",
        "magenta": "#B080D0",
        "cyan": "#3A9BA5",
        "white": "#A5A8AF",
        "bright_black": "#968D84",
        "bright_red": "#FF7A7E",
        "bright_green": "#6BCF70",
        "bright_yellow": "#FFBD4A",
        "bright_blue": "#6B8AD8",
        "bright_magenta": "#BB8EDA",
        "bright_cyan": "#5CBDC7",
        "bright_white": "#DCD8D4",
    },
    # Per-theme semantic overrides (dark has none)
    "semantic": {},
}

# ── Light Theme ─────────────────────────────────────────────
# Warm paper: a more visible ivory tint, paired with espresso dark.
# The main and dim surfaces are the same in the Emacs and browser themes.
_light = {
    # Background ramp
    "bg_deep": "#FCFBF7",
    "bg": "#F3EDDF",
    "bg_dim": "#EAE2D2",
    "bg_alt": "#E5E1D6",
    "bg_hl": "#D6D2C6",
    "bg_overlay": "#C7C2B6",
    # Foreground ramp
    "fg": "#1B1916",
    "fg_dim": "#3A3733",
    "fg_subtle": "#5C5852",
    "fg_muted": "#7D7871",
    # Core colors
    "blue": "#23438E",
    "blue_dim": "#1B3470",
    "blue_bright": "#2E55B0",
    "red": "#C4181F",
    "red_dim": "#9E1319",
    "red_bright": "#D4252C",
    "green": "#246C29",
    "green_dim": "#1E5C23",
    "green_bright": "#43AD49",
    "orange": "#7A4E02",
    "orange_dim": "#7A4E02",
    "orange_bright": "#FEA413",
    # Extended
    "magenta": "#7A4FA0",
    "magenta_dim": "#613E80",
    "magenta_bright": "#9B6ABF",
    "cyan": "#236068",
    "cyan_dim": "#236068",
    "cyan_bright": "#3A9BA5",
    "yellow": "#745E12",
    "yellow_dim": "#6A5510",
    "yellow_bright": "#C9A63E",
    # Utility
    "cursor": "#1B1916",
    "selection": "#D6E3F3",
    "border": "#D6D2C6",
    "comment": "#5C5852",
    # ANSI 16
    "ansi": {
        "black": "#1B1916",
        "red": "#C4181F",
        "green": "#246C29",
        "yellow": "#7A4E02",  # orange: AA on ivory & bg_dim (6.16 / 5.59)
        "blue": "#23438E",
        "magenta": "#7A4FA0",
        "cyan": "#236068",
        "white": "#E5E1D6",
        "bright_black": "#5C5852",
        "bright_red": "#D4252C",
        "bright_green": "#43AD49",
        "bright_yellow": "#FEA413",
        "bright_blue": "#2E55B0",
        "bright_magenta": "#9B6ABF",
        "bright_cyan": "#3A9BA5",
        "bright_white": "#F3EDDF",
    },
    # Per-theme semantic overrides
    "semantic": {},
}

# Emacs prose accents: document title, primary/secondary headings, lower levels.
# Separate from syntax and other tools' heading semantics.
_dark["emacs_headings"] = ["#FEA413", "#D9B37A", "#B6B0AC"]
_light["emacs_headings"] = ["#B74725", "#B74725", "#5C5852"]

# ── Semantic Mappings ───────────────────────────────────────
_semantic = {
    "keyword": "blue",
    "builtin": "blue_bright",
    "function": "cyan",
    "string": "green",
    "type": "magenta",
    "constant": "orange",
    "number": "orange",
    "variable": "fg",
    "parameter": "fg_dim",
    "operator": "fg_subtle",
    "comment": "comment",
    "error": "red",
    "warning": "orange",
    "info": "blue",
    "hint": "cyan",
    "success": "green",
    "added": "green",
    "changed": "orange",
    "removed": "red",
    # Heading rainbow (1-8 cycle)
    "heading1": "blue",
    "heading2": "magenta",
    "heading3": "cyan",
    "heading4": "green",
    "heading5": "yellow",
    "heading6": "red",
    "heading7": "fg_subtle",
    "heading8": "blue_bright",
}

# ── Computed: Chart Colors ──────────────────────────────────
_dark_chart_bases = [
    _dark["blue"],
    _dark["orange"],
    _dark["green"],
    _dark["magenta"],
    _dark["cyan"],
    _dark["red"],
]
_light_chart_bases = [
    _light["blue"],
    _light["orange"],
    _light["green"],
    _light["magenta"],
    _light["cyan"],
    _light["red"],
]

_dark["chart"] = {
    "series": chart_series(_dark_chart_bases, 12),
    "band_bg": rgba(_dark["blue"], 0.12),
    "band_alt_bg": rgba(_dark["orange"], 0.10),
}

_light["chart"] = {
    "series": chart_series(_light_chart_bases, 12),
    "band_bg": rgba(_light["blue"], 0.08),
    "band_alt_bg": rgba(_light["orange"], 0.07),
}

# ── Chart-Specific Colors (WCAG AA + colorblind validated) ──
# Order: blue, orange, green, red, teal, purple
# These are chart-only overrides — terminal/editor palette is unchanged.
_light["chart_bases"] = [
    "#23438E",  # blue (unchanged)
    "#C25609",  # orange (darkened for AA on white, CR=4.54)
    "#017939",  # green (hue-shifted for colorblind safety, CR=5.53)
    "#C4181F",  # red (unchanged, CR=6.00)
    "#2D7A82",  # teal (unchanged, CR=4.98)
    "#873D8E",  # purple (hue 295°, CR=6.80)
]
_light["chart_midtones"] = [
    "#6278AB",  # blue midtone (CR=4.38)
    "#A7693E",  # orange midtone (CR=4.44)
    "#517D5B",  # green midtone: sage (CR=4.74); far from ink and teal, CVD-checked
    "#B75B5F",  # red midtone (CR=4.49)
    "#56898E",  # teal midtone (CR=3.91)
    "#96699A",  # purple midtone (CR=4.39)
]

_dark["chart_bases"] = [
    _dark["blue"],      # #5C8CFF
    _dark["orange"],    # #FEA413
    _dark["green"],     # #3DDC84
    _dark["red"],       # #FF5C5C
    _dark["cyan"],      # #3A9BA5
    _dark["magenta"],   # #A274C3
]
_dark["chart_midtones"] = [
    _dark["blue_bright"],     # #6B8AD8
    _dark["orange_bright"],   # #FFBD4A
    _dark["green_bright"],    # #6BCF70
    _dark["red_bright"],      # #E85B61
    _dark["cyan_bright"],     # #5CBDC7
    _dark["magenta_bright"],  # #BB8EDA
]

# SPC (Statistical Process Control) semantic palette
_light["spc"] = {
    "center_line":   "#23438E",
    "data_points":   "#5A7EB0",
    "control_limit": "#6A6A6A",
    "spec_limit":    "#C25609",
    "violation":     "#C4181F",
}
_dark["spc"] = {
    "center_line":   _dark["blue"],
    "data_points":   _dark["blue_bright"],
    "control_limit": _dark["fg_subtle"],
    "spec_limit":    _dark["orange"],
    "violation":     _dark["red"],
}

# ── Computed: Subtle Borders & Glass Backgrounds ────────────
_dark["border_subtle"] = rgba(_dark["border"], 0.5)
_dark["bg_glass"] = rgba(_dark["bg"], 0.85)
_dark["surface"] = {
    "sunken": _dark["bg_deep"],
    "base":   _dark["bg"],
    "raised": _dark["bg_alt"],
    "ring":   _dye["orange"],
}

_light["border_subtle"] = rgba(_light["border"], 0.5)
_light["bg_glass"] = rgba(_light["bg"], 0.85)
_light["surface"] = {
    "sunken": _light["bg_deep"],
    "base":   _light["bg"],
    "raised": _light["bg_alt"],
    "ring":   _dye["blue"],
}

# ── Motion / Animation Tokens ──────────────────────────────
_motion = {
    "ease_out_expo":    "cubic-bezier(0.16, 1, 0.3, 1)",
    "ease_spring":      "cubic-bezier(0.34, 1.56, 0.64, 1)",
    "transition_theme": "0.5s cubic-bezier(0.16, 1, 0.3, 1)",
}

# ── Exported Palette ────────────────────────────────────────
PALETTE: dict = {
    "dye": _dye,
    "dark": _dark,
    "light": _light,
    "semantic": _semantic,
    "motion": _motion,
}
