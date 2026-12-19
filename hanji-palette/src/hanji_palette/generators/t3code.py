"""Generate the T3 Code app theme from the hanji palette.

Roles that match a palette colour read it from the palette; the rest are fixed warm
tints (amber parchment in light, amber espresso in dark) chosen for this app.
"""
import json

# role -> palette key, or a literal "#rrggbb" tint
# errorForeground, warningForeground and updateForeground are text on the tinted
# *Surface banners, not text on the solid colour.
ROLES = {
    "light": {
        "canvas": "bg",
        "chrome": "bg_dim",
        "toolbar": "#eee6d5",
        "toolbarForeground": "fg",
        "toolbarBorder": "bg_hl",
        "toolbarControl": "#f4eee0",
        "toolbarControlForeground": "fg",
        "toolbarControlHover": "#e4dac4",
        "surface": "#f6f0e1",
        "surfaceRaised": "#f8f2e4",
        "surfaceOverlay": "#faf4e7",
        "text": "fg",
        "textMuted": "#666159",
        "border": "bg_hl",
        "input": "#f7f1e3",
        "focus": "orange",
        "accent": "orange",
        "accentForeground": "#fcfaf4",
        "secondary": "#e5dfd0",
        "secondaryForeground": "fg_dim",
        "muted": "bg_alt",
        "mutedForeground": "fg_subtle",
        "placeholder": "#666159",
        "secondaryLabel": "fg_subtle",
        "iconMuted": "#666159",
        "error": "red",
        "errorForeground": "red_dim",
        "errorSurface": "#f5e3de",
        "warning": "#8a5702",
        "warningForeground": "orange_dim",
        "warningSurface": "#f5e8cc",
        "update": "green",
        "updateForeground": "green_dim",
        "updateSurface": "#ebf3e7",
        "accentSurface": "#efe2c4",
        "accentSurfaceForeground": "#734802",
        "messageSurface": "#efe3c6",
        "messageForeground": "fg",
        "messageAction": "#e3d3ae",
        "messageActionForeground": "fg",
        "messageActionHover": "#d6c296",
        "codeBackground": "bg_alt",
        "codeForeground": "fg",
        "searchMatchBackground": "yellow_bright",
        "searchMatchForeground": "fg",
        "searchMatchActiveBackground": "orange_bright",
        "searchMatchActiveForeground": "#161412",
        "sidebar": "bg_dim",
        "sidebarForeground": "fg",
        "sidebarMutedForeground": "fg_subtle",
        "sidebarControlSurface": "bg",
        "sidebarRowHover": "#e3dac6",
        "sidebarRowActive": "#ddd0b3",
        "sidebarRowSelected": "#e8d8b5",
        "sidebarBorder": "bg_hl",
        "terminalBackground": "bg_alt",
        "terminalForeground": "fg",
        "terminalCursor": "orange",
        "terminalSelection": "#e5d3aa",
        "terminalScrollbar": "#a89d8a",
        "terminalScrollbarHover": "#666159",
    },
    "dark": {
        "canvas": "bg",
        "chrome": "#181614",
        "toolbar": "#211e1b",
        "toolbarForeground": "fg",
        "toolbarBorder": "bg_hl",
        "toolbarControl": "#2a2622",
        "toolbarControlForeground": "fg",
        "toolbarControlHover": "#363029",
        "surface": "#262320",
        "surfaceRaised": "#2e2a25",
        "surfaceOverlay": "#36312b",
        "text": "fg",
        "textMuted": "#aba298",
        "border": "bg_hl",
        "input": "#2a2622",
        "focus": "orange",
        "accent": "orange",
        "accentForeground": "bg_deep",
        "secondary": "#2c2722",
        "secondaryForeground": "fg",
        "muted": "#2a2622",
        "mutedForeground": "fg_dim",
        "placeholder": "#a89f96",
        "secondaryLabel": "fg_dim",
        "iconMuted": "#aba298",
        "error": "red",
        "errorForeground": "red",
        "errorSurface": "#3b2422",
        "warning": "orange",
        "warningForeground": "orange_bright",
        "warningSurface": "#3a3020",
        "update": "green",
        "updateForeground": "green",
        "updateSurface": "#1f352a",
        "accentSurface": "#3d2f1a",
        "accentSurfaceForeground": "orange_bright",
        "messageSurface": "#382c1b",
        "messageForeground": "#efe7db",
        "messageAction": "#4a3a22",
        "messageActionForeground": "#f3eddf",
        "messageActionHover": "#594629",
        "codeBackground": "bg_deep",
        "codeForeground": "fg",
        "searchMatchBackground": "yellow",
        "searchMatchForeground": "bg_deep",
        "searchMatchActiveBackground": "orange",
        "searchMatchActiveForeground": "bg_deep",
        "sidebar": "#181614",
        "sidebarForeground": "fg",
        "sidebarMutedForeground": "#b6ada3",
        "sidebarControlSurface": "#262320",
        "sidebarRowHover": "#27231f",
        "sidebarRowActive": "#352b1d",
        "sidebarRowSelected": "#3f311c",
        "sidebarBorder": "bg_hl",
        "terminalBackground": "bg_deep",
        "terminalForeground": "fg",
        "terminalCursor": "orange",
        "terminalSelection": "#4a3820",
        "terminalScrollbar": "#4a433d",
        "terminalScrollbarHover": "#786e64",
    },
}

CSS = """\
[data-slot="sidebar-inner"] {
  background: linear-gradient(180deg, rgba(238, 229, 209, 0.90), rgba(232, 222, 200, 0.88)) !important;
  box-shadow: inset -1px 0 0 rgba(168, 138, 86, 0.22) !important;
}

[data-chat-header] {
  background: rgba(243, 236, 218, 0.78) !important;
  backdrop-filter: blur(14px) saturate(1.2) !important;
  -webkit-backdrop-filter: blur(14px) saturate(1.2) !important;
  box-shadow: inset 0 -1px 0 rgba(168, 138, 86, 0.18) !important;
}

[data-slot="composer-host"],
[data-slot="dialog-popup"],
[data-slot="popover-popup"],
[data-slot="menu-popup"],
[data-slot="tooltip-popup"],
[data-thread-details-card] {
  background: linear-gradient(180deg, rgba(249, 242, 223, 0.78), rgba(242, 231, 205, 0.72)) !important;
  box-shadow: inset 0 1px 0 rgba(255, 252, 242, 0.82), inset 0 0 0 1px rgba(178, 145, 88, 0.26), 0 10px 28px rgba(88, 60, 22, 0.10) !important;
  backdrop-filter: blur(16px) saturate(1.25) !important;
  -webkit-backdrop-filter: blur(16px) saturate(1.25) !important;
}

[data-slot="composer-host"] {
  background: linear-gradient(180deg, rgba(248, 240, 219, 0.76), rgba(241, 229, 201, 0.70)) !important;
}

[data-user-message-bubble] {
  background: linear-gradient(180deg, rgba(241, 228, 196, 0.92), rgba(235, 218, 180, 0.88)) !important;
  box-shadow: inset 0 1px 0 rgba(255, 251, 238, 0.75), inset 0 0 0 1px rgba(176, 136, 66, 0.28) !important;
}

.dark [data-slot="sidebar-inner"] {
  background: linear-gradient(180deg, rgba(27, 24, 21, 0.92), rgba(22, 20, 17, 0.90)) !important;
  box-shadow: inset -1px 0 0 rgba(254, 184, 88, 0.10) !important;
}

.dark [data-chat-header] {
  background: rgba(32, 28, 23, 0.76) !important;
  backdrop-filter: blur(14px) saturate(1.25) !important;
  -webkit-backdrop-filter: blur(14px) saturate(1.25) !important;
  box-shadow: inset 0 -1px 0 rgba(254, 184, 88, 0.12) !important;
}

.dark [data-slot="composer-host"],
.dark [data-slot="dialog-popup"],
.dark [data-slot="popover-popup"],
.dark [data-slot="menu-popup"],
.dark [data-slot="tooltip-popup"],
.dark [data-thread-details-card] {
  background: linear-gradient(180deg, rgba(52, 43, 33, 0.78), rgba(35, 30, 24, 0.74)) !important;
  box-shadow: inset 0 1px 0 rgba(254, 198, 118, 0.18), inset 0 0 0 1px rgba(254, 176, 78, 0.12), 0 12px 32px rgba(10, 7, 3, 0.38) !important;
  backdrop-filter: blur(18px) saturate(1.28) !important;
  -webkit-backdrop-filter: blur(18px) saturate(1.28) !important;
}

.dark [data-slot="composer-host"] {
  background: linear-gradient(180deg, rgba(48, 40, 31, 0.76), rgba(33, 28, 23, 0.72)) !important;
}

.dark [data-user-message-bubble] {
  background: linear-gradient(180deg, rgba(66, 51, 31, 0.90), rgba(54, 41, 25, 0.88)) !important;
  box-shadow: inset 0 1px 0 rgba(254, 196, 112, 0.18), inset 0 0 0 1px rgba(254, 176, 78, 0.18) !important;
}
"""


def _resolve(palette: dict, theme: str) -> dict:
    t = palette[theme]
    return {
        role: (ref if ref.startswith("#") else t[ref]).lower()
        for role, ref in ROLES[theme].items()
    }


def generate_t3code(palette: dict) -> str:
    """One T3 Code theme file with light and dark variants."""
    light = _resolve(palette, "light")
    dark = _resolve(palette, "dark")
    theme = {
        "name": "Hanji",
        "appearance": "light",
        "canvas": light["canvas"],
        "accent": light["accent"],
        "variants": {"light": light, "dark": dark},
        "css": CSS,
    }
    return json.dumps(theme, indent=2) + "\n"
