"""Generate Xcode .xccolortheme files from the hanji palette."""

import plistlib

from hanji_palette.palette import get_semantic_colors


def _xcode_color(hex_color: str) -> str:
    """Xcode stores colours as 'r g b a' floats in sRGB, 0-1."""
    h = hex_color.lstrip("#")
    parts = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return " ".join([f"{v:.6f}".rstrip("0").rstrip(".") or "0" for v in parts] + ["1"])


# Syntax keys follow Xcode's own theme keys; colours come from the same semantic
# roles as bat and Neovim, so Xcode matches the other tools.
_SYNTAX_ROLES = {
    "xcode.syntax.attribute": "function",
    "xcode.syntax.character": "string",
    "xcode.syntax.comment": "comment",
    "xcode.syntax.comment.doc": "comment",
    "xcode.syntax.declaration.other": "keyword",
    "xcode.syntax.declaration.type": "type",
    "xcode.syntax.identifier.class": "type",
    "xcode.syntax.identifier.class.system": "builtin",
    "xcode.syntax.identifier.constant": "constant",
    "xcode.syntax.identifier.constant.system": "builtin",
    "xcode.syntax.identifier.function": "function",
    "xcode.syntax.identifier.function.system": "builtin",
    "xcode.syntax.identifier.macro": "keyword",
    "xcode.syntax.identifier.macro.system": "builtin",
    "xcode.syntax.identifier.type": "type",
    "xcode.syntax.identifier.type.system": "builtin",
    "xcode.syntax.identifier.variable": "variable",
    "xcode.syntax.identifier.variable.system": "builtin",
    "xcode.syntax.keyword": "keyword",
    "xcode.syntax.markup.aside.kind": "info",
    "xcode.syntax.markup.code": "string",
    "xcode.syntax.number": "number",
    "xcode.syntax.preprocessor": "keyword",
    "xcode.syntax.string": "string",
    "xcode.syntax.url": "info",
}

_SYNTAX_FONT_WEIGHT = {
    "xcode.syntax.keyword": "SFMono-Semibold",
    "xcode.syntax.mark": "SFMono-Bold",
    "xcode.syntax.comment.doc.keyword": "SFMono-Bold",
}


def generate_xcode(palette: dict, theme: str) -> str:
    """Generate an Xcode colour theme as an XML property list."""
    t = palette[theme]
    sem = get_semantic_colors(palette, theme)

    syntax = {key: _xcode_color(sem[role]) for key, role in _SYNTAX_ROLES.items()}
    syntax["xcode.syntax.plain"] = _xcode_color(t["fg"])
    syntax["xcode.syntax.mark"] = _xcode_color(t["fg_subtle"])
    syntax["xcode.syntax.comment.doc.keyword"] = _xcode_color(t["fg_subtle"])

    fonts = {key: f"{_SYNTAX_FONT_WEIGHT.get(key, 'SFMono-Regular')} - 12.0" for key in syntax}

    colors = {
        "DVTConsoleDebuggerInputTextColor": _xcode_color(t["fg"]),
        "DVTConsoleDebuggerOutputTextColor": _xcode_color(t["fg_dim"]),
        "DVTConsoleDebuggerPromptTextColor": _xcode_color(t["blue"]),
        "DVTConsoleExectuableInputTextColor": _xcode_color(t["fg"]),
        "DVTConsoleExectuableOutputTextColor": _xcode_color(t["fg_dim"]),
        "DVTConsoleTextBackgroundColor": _xcode_color(t["bg"]),
        "DVTConsoleTextInsertionPointColor": _xcode_color(t["cursor"]),
        "DVTConsoleTextSelectionColor": _xcode_color(t["selection"]),
        "DVTDebuggerInstructionPointerColor": _xcode_color(t["yellow"]),
        "DVTMarkupTextBackgroundColor": _xcode_color(t["bg_dim"]),
        "DVTMarkupTextBorderColor": _xcode_color(t["border"]),
        "DVTMarkupTextEmphasisColor": _xcode_color(t["fg"]),
        "DVTMarkupTextInlineCodeColor": _xcode_color(sem["string"]),
        "DVTMarkupTextLinkColor": _xcode_color(t["blue"]),
        "DVTMarkupTextNormalColor": _xcode_color(t["fg"]),
        "DVTMarkupTextOtherHeadingColor": _xcode_color(t["fg_subtle"]),
        "DVTMarkupTextPrimaryHeadingColor": _xcode_color(t["fg"]),
        "DVTMarkupTextSecondaryHeadingColor": _xcode_color(t["fg"]),
        "DVTMarkupTextStrongColor": _xcode_color(t["fg"]),
        "DVTScrollbarMarkerAnalyzerColor": _xcode_color(t["magenta"]),
        "DVTScrollbarMarkerBreakpointColor": _xcode_color(t["blue"]),
        "DVTScrollbarMarkerDiffColor": _xcode_color(t["fg_muted"]),
        "DVTScrollbarMarkerDiffConflictColor": _xcode_color(t["red"]),
        "DVTScrollbarMarkerErrorColor": _xcode_color(t["red"]),
        "DVTScrollbarMarkerRuntimeIssueColor": _xcode_color(t["magenta"]),
        "DVTScrollbarMarkerWarningColor": _xcode_color(t["orange"]),
        "DVTSourceTextBackground": _xcode_color(t["bg"]),
        "DVTSourceTextBlockDimBackgroundColor": _xcode_color(t["bg_alt"]),
        "DVTSourceTextCurrentLineHighlightColor": _xcode_color(t["bg_dim"]),
        "DVTSourceTextInsertionPointColor": _xcode_color(t["cursor"]),
        "DVTSourceTextInvisiblesColor": _xcode_color(t["fg_muted"]),
        "DVTSourceTextSelectionColor": _xcode_color(t["selection"]),
    }

    theme_dict = {
        **colors,
        "DVTFontAndColorVersion": 1,
        "DVTLineSpacing": 1.1,
        "DVTSourceTextSyntaxColors": syntax,
        "DVTSourceTextSyntaxFonts": fonts,
    }
    return plistlib.dumps(theme_dict, fmt=plistlib.FMT_XML, sort_keys=True).decode("utf-8")
