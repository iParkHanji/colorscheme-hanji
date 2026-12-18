"""Generate delta gitconfig include from the hanji palette."""

from hanji_palette.colors import hex_to_rgb
from hanji_palette.palette import get_semantic_colors


def _blend(fg_hex: str, bg_hex: str, alpha: float) -> str:
    """Blend fg into bg at alpha (0-1), return #RRGGBB."""
    fg = hex_to_rgb(fg_hex)
    bg = hex_to_rgb(bg_hex)
    r = int(fg[0] * alpha + bg[0] * (1 - alpha))
    g = int(fg[1] * alpha + bg[1] * (1 - alpha))
    b = int(fg[2] * alpha + bg[2] * (1 - alpha))
    return f"#{r:02X}{g:02X}{b:02X}"


def _feature(palette: dict, theme: str) -> str:
    """One [delta "hanji-<theme>"] feature block."""
    t = palette[theme]
    sem = get_semantic_colors(palette, theme)
    bg = t["bg"]

    # Subtle tinted backgrounds matching editor diff aesthetics (nvim/emacs)
    add_bg = _blend(t["green"], bg, 0.12)
    del_bg = _blend(t["red"], bg, 0.12)
    add_emph_bg = _blend(t["green"], bg, 0.25)
    del_emph_bg = _blend(t["red"], bg, 0.25)

    return f"""\
[delta "hanji-{theme}"]
    syntax-theme = hanji-{theme}
    {theme} = true
    minus-style = syntax "{del_bg}"
    minus-emph-style = syntax "{del_emph_bg}"
    plus-style = syntax "{add_bg}"
    plus-emph-style = syntax "{add_emph_bg}"
    inline-hint-style = "{t["fg_muted"]}"
    line-numbers-minus-style = "{sem["removed"]}"
    line-numbers-plus-style = "{sem["added"]}"
    line-numbers-zero-style = "{t["fg_muted"]}"
    commit-decoration-style = "{t["blue"]}" ol
    file-style = "{t["fg"]}" bold
    file-decoration-style = "{t["blue"]}" ul
    hunk-header-decoration-style = "{t["cyan"]}" box
    hunk-header-style = file line-number "{t["fg_dim"]}"
"""


def _solid_feature(palette: dict, theme: str) -> str:
    """One [delta "hanji-<theme>-solid"] feature block: the page colour behind everything.

    delta colours only behind the text it prints, and the plain features leave
    unchanged lines, line numbers and headers on the terminal's own background.
    On a pane whose real colour differs from the theme (some apps draw a dark
    pane while reporting a light one) that text cannot be read. Used on top of
    hanji-<theme>, this feature gives each of those a background.
    """
    t = palette[theme]
    sem = get_semantic_colors(palette, theme)
    bg = t["bg"]
    return f"""\
[delta "hanji-{theme}-solid"]
    zero-style = syntax "{bg}"
    line-numbers-zero-style = "{t["fg_muted"]}" "{bg}"
    line-numbers-minus-style = "{sem["removed"]}" "{bg}"
    line-numbers-plus-style = "{sem["added"]}" "{bg}"
    line-numbers-left-style = "{t["fg_muted"]}" "{bg}"
    line-numbers-right-style = "{t["fg_muted"]}" "{bg}"
    file-style = "{t["fg"]}" bold "{bg}"
    commit-style = "{t["fg"]}" bold "{bg}"
    hunk-header-style = file line-number "{t["fg_dim"]}" "{bg}"
    hunk-header-file-style = "{t["fg_dim"]}" bold "{bg}"
    hunk-header-line-number-style = "{t["cyan"]}" "{bg}"
"""


def generate_delta(palette: dict) -> str:
    """Generate a gitconfig include with hanji-dark and hanji-light delta features.

    The file defines delta features only. It sets no [color] section, so
    including it does not change git's own colours.
    """
    return (
        "# Hanji — delta features (hanji-dark, hanji-light)\n"
        "# Include in ~/.gitconfig:  [include] path = /path/to/colorscheme-hanji/delta-hanji/hanji.gitconfig\n"
        "# then pick one:            [delta] features = hanji-dark   (or hanji-light)\n"
        "# The syntax themes come from bat-hanji (install those for bat first).\n"
        "# hanji-dark-solid and hanji-light-solid add the page colour behind unchanged lines,\n"
        "# numbers and headers; the delta-hanji script beside this file uses them (see README.md).\n\n"
        + _feature(palette, "dark")
        + "\n"
        + _feature(palette, "light")
        + "\n"
        + _solid_feature(palette, "dark")
        + "\n"
        + _solid_feature(palette, "light")
    )
