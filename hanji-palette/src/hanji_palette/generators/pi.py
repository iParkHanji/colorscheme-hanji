"""Generate Pi coding agent themes (pi.dev, @earendil-works/pi-coding-agent) from the hanji palette.

Pi reads JSON themes from ~/.pi/agent/themes/ (schema: https://pi.dev/schemas/theme.schema.json).
Theme objects are strict: only `$schema`, `name`, `appearance`, `vars`, `colors` and `export` are allowed, and
`colors` must fill every required role. Roles follow the editor themes: syntax from `get_semantic_colors`,
accent = the ring colour (orange on espresso, blue on ivory), as in the herdr theme.
"""

import json

from hanji_palette.palette import get_semantic_colors

# Every colour role Pi 1.5.2 accepts under `colors` (required ones plus the five optional ones).
PI_COLOR_ROLES = (
    "accent", "border", "borderAccent", "borderMuted", "success", "error", "warning", "muted", "dim", "text",
    "thinkingText", "selectedBg", "scrollbarTrack", "scrollbarThumb", "searchMatchBg", "searchMatchText",
    "userMessageBg", "userMessageText", "customMessageBg", "customMessageText", "customMessageLabel",
    "toolPendingBg", "toolSuccessBg", "toolErrorBg", "toolTitle", "toolOutput",
    "mdHeading", "mdLink", "mdLinkUrl", "mdCode", "mdCodeBlock", "mdCodeBlockBorder", "mdQuote", "mdQuoteBorder",
    "mdHr", "mdListBullet", "toolDiffAdded", "toolDiffRemoved", "toolDiffContext",
    "syntaxComment", "syntaxKeyword", "syntaxFunction", "syntaxVariable", "syntaxString", "syntaxNumber",
    "syntaxType", "syntaxOperator", "syntaxPunctuation",
    "thinkingOff", "thinkingMinimal", "thinkingLow", "thinkingMedium", "thinkingHigh", "thinkingXhigh",
    "thinkingMax", "bashMode",
)

# Backgrounds that body text sits on; the tests hold `text` to WCAG AA (4.5:1) on each.
PI_TEXT_BACKGROUNDS = ("userMessageBg", "customMessageBg", "toolPendingBg", "toolSuccessBg", "toolErrorBg",
                       "selectedBg", "searchMatchBg")


def _mix(base: str, tint: str, amount: float) -> str:
    """Blend `amount` of `tint` into `base` (both #RRGGBB): a tinted panel on the page colour."""
    b = [int(base.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    t = [int(tint.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    return "#" + "".join(f"{round(x + (y - x) * amount):02X}" for x, y in zip(b, t))


def pi_theme(palette: dict, theme: str) -> dict:
    """The Pi theme object for `theme` ("dark" or "light")."""
    t = palette[theme]
    s = get_semantic_colors(palette, theme)
    dark = theme == "dark"
    accent = t["surface"]["ring"]  # #FEA413 on espresso, #23438E on ivory
    tint = 0.18 if dark else 0.12  # panel tint strength
    vars_ = {
        "bg": t["bg"], "text": t["fg"], "muted": t["fg_dim"], "dim": t["fg_subtle"], "faint": t["fg_muted"],
        "accent": accent, "blue": t["blue"], "orange": t["orange"], "green": t["green"], "red": t["red"],
        "yellow": t["yellow"], "magenta": t["magenta"], "cyan": t["cyan"], "comment": s["comment"],
        "line": t["border"],
    }
    colors = {
        "accent": "accent",
        "border": "blue",
        "borderAccent": "accent",
        "borderMuted": "line",
        "success": "green",
        "error": "red",
        "warning": s["warning"],
        "muted": "muted",
        "dim": "dim",
        "text": "text",
        "thinkingText": "comment",
        # Pi shows muted descriptions on the selected row: the palette's dark selection (#2E4C7A) leaves fg_dim at
        # 4.03:1, so dark uses a deeper blue tint (5.17:1); ivory keeps the palette selection (9.1:1).
        "selectedBg": _mix(t["bg"], t["blue"], 0.28) if dark else t["selection"],
        "scrollbarTrack": t["bg_hl"],
        "scrollbarThumb": "faint",
        "searchMatchBg": _mix(t["bg"], t["orange"], 0.22),  # muted 5.02:1 dark, 8.01:1 light
        "searchMatchText": "text",
        "userMessageBg": t["bg_alt"],
        "userMessageText": "text",
        "customMessageBg": _mix(t["bg"], t["magenta"], tint),
        "customMessageText": "muted",
        "customMessageLabel": "magenta",
        "toolPendingBg": t["bg_dim"],
        "toolSuccessBg": _mix(t["bg"], t["green"], tint),
        "toolErrorBg": _mix(t["bg"], t["red"], tint),
        "toolTitle": "text",
        "toolOutput": "muted",
        "mdHeading": s["heading1"],
        "mdLink": s["info"],
        "mdLinkUrl": "comment",
        "mdCode": s["function"],
        "mdCodeBlock": "muted",
        "mdCodeBlockBorder": "line",
        "mdQuote": "muted",
        "mdQuoteBorder": "line",
        "mdHr": "line",
        "mdListBullet": "accent",
        "toolDiffAdded": s["added"],
        "toolDiffRemoved": s["removed"],
        "toolDiffContext": "comment",
        "syntaxComment": "comment",
        "syntaxKeyword": s["keyword"],
        "syntaxFunction": s["function"],
        "syntaxVariable": s["variable"],
        "syntaxString": s["string"],
        "syntaxNumber": s["number"],
        "syntaxType": s["type"],
        "syntaxOperator": s["operator"],
        "syntaxPunctuation": s["operator"],
        # Thinking levels climb from quiet to the dyes: off → max
        "thinkingOff": "faint",
        "thinkingMinimal": "dim",
        "thinkingLow": "cyan",
        "thinkingMedium": "blue",
        "thinkingHigh": "magenta",
        "thinkingXhigh": "orange",
        "thinkingMax": "red",
        "bashMode": "green",
    }
    return {
        "$schema": "https://pi.dev/schemas/theme.schema.json",
        "name": f"hanji-{theme}",
        "appearance": theme,
        "vars": vars_,
        "colors": colors,
        "export": {"pageBg": t["bg"], "cardBg": t["bg_alt"], "infoBg": _mix(t["bg"], t["blue"], tint)},
    }


def generate_pi(palette: dict, theme: str) -> str:
    """Pi theme JSON text for `theme`."""
    return json.dumps(pi_theme(palette, theme), indent=2, ensure_ascii=False) + "\n"
