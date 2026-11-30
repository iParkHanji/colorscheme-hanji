from hanji_palette.palette import load_palette, resolve_color, get_semantic_colors


def test_load_palette_returns_all_sections():
    p = load_palette()
    assert "dye" in p
    assert "brand" not in p
    assert "dark" in p
    assert "light" in p
    assert "semantic" in p


def test_dark_has_bg_and_fg():
    p = load_palette()
    assert p["dark"]["bg"] == "#1E1C1A"
    assert p["dark"]["fg"] == "#DCD8D4"


def test_dark_ansi_has_16_colors():
    p = load_palette()
    ansi = p["dark"]["ansi"]
    assert len(ansi) == 16


def test_semantic_has_keyword():
    p = load_palette()
    assert p["semantic"]["keyword"] == "blue"


def test_resolve_color_from_theme():
    p = load_palette()
    assert resolve_color(p, "dark", "blue") == "#5C8CFF"


def test_resolve_color_falls_back_to_dye():
    p = load_palette()
    # "bg" exists only in dark theme, not in the dyes — test theme lookup
    assert resolve_color(p, "dark", "bg") == "#1E1C1A"


def test_get_semantic_colors():
    p = load_palette()
    sem = get_semantic_colors(p, "dark")
    assert sem["keyword"] == "#5C8CFF"   # blue in dark theme
    assert sem["string"] == "#3DDC84"    # green in dark theme
    assert sem["constant"] == "#FEA413"  # core orange in dark theme
    assert sem["number"] == "#FEA413"    # core orange in dark theme
    assert sem["error"] == "#FF5C5C"     # red in dark theme


def test_dye_values_unchanged():
    p = load_palette()
    assert p["dye"]["green"] == "#43AD49"
    assert p["dye"]["orange"] == "#FEA413"
    assert p["dye"]["blue"] == "#23438E"
    assert p["dye"]["red"] == "#D4252C"
    assert p["dye"]["gray"] == "#A5A8AF"


# ── Light theme: warm ivory (2026-11-07) ────────────────────
from hanji_palette.validate import contrast_ratio


def test_light_bg_is_ivory():
    p = load_palette()
    assert p["light"]["bg"] == "#F3EDDF"


def test_light_semantic_roles_pass_aa():
    p = load_palette()
    bg = p["light"]["bg"]
    low = {role: round(contrast_ratio(c, bg), 2)
           for role, c in get_semantic_colors(p, "light").items()
           if contrast_ratio(c, bg) < 4.5}
    assert low == {}


def test_light_ansi_normal_colors_pass_aa():
    """ANSI 1-6 are the colors terminal programs print text in."""
    p = load_palette()
    t = p["light"]
    low = {k: round(contrast_ratio(t["ansi"][k], t["bg"]), 2)
           for k in ("red", "green", "yellow", "blue", "magenta", "cyan")
           if contrast_ratio(t["ansi"][k], t["bg"]) < 4.5}
    assert low == {}


def test_light_neutrals_are_warm():
    """Light grays lean warm (red > blue), like the dark theme's browns."""
    p = load_palette()
    t = p["light"]
    keys = ("bg_deep", "bg", "bg_dim", "bg_alt", "bg_hl", "bg_overlay",
            "fg", "fg_dim", "fg_subtle", "fg_muted", "comment", "border")
    cool = [k for k in keys if int(t[k][1:3], 16) <= int(t[k][5:7], 16)]
    assert cool == []


def test_chart_series_has_twelve_distinct_colours():
    """A 12-level discrete scale needs 12 different colours (levels 3 and 9 once shared green)."""
    p = load_palette()
    for mode in ("light", "dark"):
        series = p[mode]["chart_bases"] + p[mode]["chart_midtones"]
        assert len(series) == 12
        assert len({c.upper() for c in series}) == 12, mode


def test_gghanji_palettes_match_the_chart_series():
    """gghanji keeps its own copy of the chart colours in R/palettes.R; it must not drift."""
    import re
    from pathlib import Path
    src = (Path(__file__).resolve().parents[2] / "gghanji" / "R" / "palettes.R").read_text()
    p = load_palette()
    for mode in ("light", "dark"):
        block = re.search(rf"\.hanji_{mode}_12 <- c\((.*?)\)", src, re.S).group(1)
        r_colours = [c.upper() for c in re.findall(r'"(#[0-9A-Fa-f]{6})"', block)]
        assert r_colours == [c.upper() for c in p[mode]["chart_bases"] + p[mode]["chart_midtones"]], mode
