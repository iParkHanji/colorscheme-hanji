from hanji_palette.palette import load_palette
from hanji_palette.generators.bat import generate_bat
from hanji_palette.generators.delta import generate_delta
from hanji_palette.generators.lazygit import generate_lazygit
from hanji_palette.generators.fzf import generate_fzf
from hanji_palette.generators.lsd import generate_lsd
from hanji_palette.generators.fish import generate_fish
from hanji_palette.generators.chrome import generate_chrome
from hanji_palette.generators.raycast import generate_raycast
from hanji_palette.generators.kitty import generate_kitty
from hanji_palette.generators.yazi import generate_yazi
from hanji_palette.generators.slack import generate_slack
from hanji_palette.generators.css import generate_css
from hanji_palette.generators.safari import generate_safari

def test_generate_bat_dark():
    palette = load_palette()
    result = generate_bat(palette, "dark")
    assert '<?xml version="1.0"' in result
    assert "Hanji Dark" in result
    assert "#DCD8D4" in result  # foreground (no background — inherits terminal bg)
    assert "background" not in result.lower().split("foreground")[0]  # no bg key before fg
    assert "comment" in result.lower()
    assert "keyword" in result.lower()

def test_generate_bat_light():
    palette = load_palette()
    result = generate_bat(palette, "light")
    assert "Hanji Light" in result
    assert "#1B1916" in result  # foreground (no background — inherits terminal bg)

def test_generate_delta():
    palette = load_palette()
    result = generate_delta(palette)
    assert "[delta" in result
    assert "syntax-theme" in result
    assert "plus-style" in result
    assert "minus-style" in result


def _git_config(path, *args):
    import subprocess
    r = subprocess.run(["git", "config", "-f", str(path), *args], capture_output=True, text=True)
    return r.stdout.strip()


def test_delta_has_light_and_dark_features_and_leaves_git_colours_alone(tmp_path):
    """Including the file adds delta features only; it must not recolour every git diff."""
    palette = load_palette()
    conf = tmp_path / "hanji.gitconfig"
    conf.write_text(generate_delta(palette))
    for mode, flag in (("dark", "dark"), ("light", "light")):
        assert _git_config(conf, "--get", f"delta.hanji-{mode}.syntax-theme") == f"hanji-{mode}"
        assert _git_config(conf, "--type=bool", "--get", f"delta.hanji-{mode}.{flag}") == "true"
        assert palette[mode]["blue"] in _git_config(conf, "--get", f"delta.hanji-{mode}.file-decoration-style")
    assert _git_config(conf, "--get-regexp", r"^color\.") == ""

def test_delta_solid_features_paint_the_page_colour(tmp_path):
    """The -solid features put the theme background behind text delta leaves unpainted."""
    palette = load_palette()
    conf = tmp_path / "hanji.gitconfig"
    conf.write_text(generate_delta(palette))
    for mode in ("dark", "light"):
        bg = palette[mode]["bg"]
        for key in ("zero-style", "file-style", "line-numbers-zero-style", "hunk-header-style"):
            assert _git_config(conf, "--get", f"delta.hanji-{mode}-solid.{key}").endswith(f'{bg}')
        # They are add-ons: no light/dark switch or syntax theme of their own.
        assert _git_config(conf, "--get", f"delta.hanji-{mode}-solid.syntax-theme") == ""


def test_delta_hanji_pager_gives_every_cell_a_background(tmp_path):
    """The pager filter leaves no cell on the terminal's own background and pads each row."""
    import re
    import shutil
    import subprocess
    from pathlib import Path

    pager = Path(__file__).resolve().parents[2] / "delta-hanji" / "delta-hanji-pager"
    if not (pager.exists() and shutil.which("bash") and shutil.which("less")):
        import pytest
        pytest.skip("delta-hanji-pager, bash or less not available")
    # Plain text, a coloured word that is then reset, a 256-colour foreground whose index (49)
    # must not be read as "default background", a wide character, and an empty row.
    sample = "plain \x1b[1;34mblue\x1b[0m tail\n\x1b[38;5;49mgreen\x1b[0m \ud55c\n\n"
    r = subprocess.run(
        ["bash", str(pager)], input=sample.encode(), capture_output=True,
        env={"PATH": __import__("os").environ["PATH"], "DELTA_HANJI_PAGE": "F3EDDF",
             "HOME": str(tmp_path), "TERM": "dumb"},
    )
    assert r.returncode == 0, r.stderr
    rows = r.stdout.decode().split("\n")[:3]
    token = re.compile(r"\x1b\[([0-9;]*)m")
    for row in rows:
        painted, pos, width = False, 0, 0
        for m in token.finditer(row):
            text = row[pos:m.start()]
            assert painted or not text, f"unpainted text {text!r} in {row!r}"
            width += sum(2 if ord(c) > 0x1100 else 1 for c in text)
            pos = m.end()
            params = m.group(1).split(";") if m.group(1) else ["0"]
            if params[:2] == ["48", "2"]:
                painted = True
            elif "0" in params[:1]:
                painted = False
        assert row[pos:] == ""
        assert width == 100  # no terminal in the test, so the filter falls back to 100 columns


def test_generate_lazygit_dark():
    palette = load_palette()
    result = generate_lazygit(palette, "dark")
    assert "activeBorderColor" in result
    assert "selectedLineBgColor" in result

def test_generate_lazygit_light():
    palette = load_palette()
    result = generate_lazygit(palette, "light")
    assert "Hanji Light" in result


def test_lazygit_cherry_picked_contrast_meets_aa():
    import re
    from hanji_palette.validate import contrast_ratio
    palette = load_palette()
    for mode in ("dark", "light"):
        text = generate_lazygit(palette, mode)
        bg = re.search(r'cherryPickedCommitBgColor:\s*\n\s*-\s*"(#[0-9A-Fa-f]{6})"', text).group(1)
        fg = re.search(r'cherryPickedCommitFgColor:\s*\n\s*-\s*"(#[0-9A-Fa-f]{6})"', text).group(1)
        assert contrast_ratio(fg, bg) >= 4.5, (mode, fg, bg, round(contrast_ratio(fg, bg), 2))


def test_generate_fzf_dark():
    palette = load_palette()
    result = generate_fzf(palette, "dark")
    assert "--color=" in result
    assert "export" in result


def test_generate_fzf_light():
    palette = load_palette()
    result = generate_fzf(palette, "light")
    assert "Hanji Light" in result


def test_fzf_highlights_meet_aa():
    import re
    from hanji_palette.validate import contrast_ratio
    palette = load_palette()
    for mode in ("dark", "light"):
        colors = dict(re.findall(r'([a-z+]+):(#[0-9A-Fa-f]{6})', generate_fzf(palette, mode)))
        for fg_key, bg_key in (("fg", "bg"), ("hl", "bg"), ("prompt", "bg"), ("marker", "bg"),
                               ("fg+", "bg+"), ("hl+", "bg+")):
            ratio = contrast_ratio(colors[fg_key], colors[bg_key])
            assert ratio >= 4.5, (mode, fg_key, colors[fg_key], bg_key, colors[bg_key], round(ratio, 2))

def test_generate_lsd_dark():
    palette = load_palette()
    result = generate_lsd(palette, "dark")
    assert "permission" in result


def test_generate_lsd_uses_lsd_theme_schema():
    """lsd 1.x rejects unknown keys and silently falls back to defaults."""
    import re
    palette = load_palette()
    for theme in ("dark", "light"):
        result = generate_lsd(palette, theme)
        top = set(re.findall(r"^([a-z-]+):", result, re.M))
        assert top <= {"user", "group", "permission", "date", "size",
                       "inode", "links", "tree-edge", "git-status"}, top
        links = result.split("links:", 1)[1].split("\n\n", 1)[0]
        assert set(re.findall(r"^  ([a-z-]+):", links, re.M)) == {"valid", "invalid"}


def test_generate_lsd_theme_is_applied_by_lsd(tmp_path):
    import re, shutil, subprocess
    if not shutil.which("lsd"):
        import pytest
        pytest.skip("lsd not installed")
    palette = load_palette()
    theme_file = tmp_path / "colors.yaml"
    theme_file.write_text(generate_lsd(palette, "dark"))
    cfg = tmp_path / "config.yaml"
    cfg.write_text(f"color:\n  theme: {theme_file}\n")
    read = re.search(r"^  read: (\d+)", theme_file.read_text(), re.M).group(1)
    out = subprocess.run(["lsd", "-l", "--config-file", str(cfg), "--color=always",
                          str(cfg)], capture_output=True, text=True).stdout
    assert f"38;5;{read}m" in out

def test_generate_lsd_light():
    palette = load_palette()
    result = generate_lsd(palette, "light")
    assert "Hanji Light" in result

def test_fish_theme_sets_session_variables_not_universal():
    """Sourcing a theme must not save colours permanently (set -U writes fish_variables)."""
    palette = load_palette()
    for mode in ("dark", "light"):
        lines = [l for l in generate_fish(palette, mode).splitlines() if l.startswith("set ")]
        assert lines and all(l.startswith("set -g fish_") for l in lines), mode

def test_generate_fish_dark():
    palette = load_palette()
    result = generate_fish(palette, "dark")
    assert "fish_color_normal" in result
    assert "fish_color_command" in result
    assert "fish_pager_color" in result

def test_generate_fish_light():
    palette = load_palette()
    result = generate_fish(palette, "light")
    assert "Hanji Light" in result

def test_generate_chrome_dark():
    palette = load_palette()
    result = generate_chrome(palette, "dark")
    import json
    manifest = json.loads(result)
    assert manifest["manifest_version"] == 3
    assert manifest["name"] == "Hanji Dark"
    assert "frame" in manifest["theme"]["colors"]
    assert "toolbar" in manifest["theme"]["colors"]
    assert manifest["theme"]["colors"]["tab_text"] == [220, 216, 212]  # #DCD8D4

def test_generate_chrome_light():
    palette = load_palette()
    result = generate_chrome(palette, "light")
    import json
    manifest = json.loads(result)
    assert manifest["name"] == "Hanji Light"
    assert manifest["theme"]["colors"]["tab_text"] == [27, 25, 22]  # #1B1916

def test_generate_raycast_dark():
    palette = load_palette()
    result = generate_raycast(palette, "dark")
    import json
    theme = json.loads(result)
    assert theme["name"] == "Hanji Dark"
    assert theme["appearance"] == "dark"
    assert theme["colors"]["background"] == "#1E1C1A"
    assert theme["colors"]["text"] == "#DCD8D4"
    assert theme["colors"]["loader"] == "#5C8CFF"

RAYCAST_COLOR_KEYS = ["background", "backgroundSecondary", "text", "selection", "loader", "red",
                      "orange", "yellow", "green", "blue", "purple", "magenta"]


def test_raycast_theme_follows_the_ray_so_theme_format():
    """Raycast's theme format (raycast/ray-so, themes/lib/theme.ts) has these fields and 12 colours."""
    import json
    palette = load_palette()
    for mode in ("dark", "light"):
        theme = json.loads(generate_raycast(palette, mode))
        assert {"name", "author", "authorUsername", "version", "appearance", "colors"} <= set(theme)
        assert theme["authorUsername"] == "kay park"
        assert theme["version"] == "1" and theme["author"] == "Kay Park"
        assert list(theme["colors"]) == RAYCAST_COLOR_KEYS
        assert theme["colors"]["purple"] != theme["colors"]["magenta"]


def test_generate_raycast_light():
    palette = load_palette()
    result = generate_raycast(palette, "light")
    import json
    theme = json.loads(result)
    assert theme["name"] == "Hanji Light"
    assert theme["appearance"] == "light"
    assert theme["colors"]["background"] == "#F3EDDF"

def test_generate_kitty_dark():
    palette = load_palette()
    result = generate_kitty(palette, "dark")
    assert "foreground" in result
    assert "background" in result
    assert "color0" in result
    assert "color15" in result
    assert "tab_bar_margin_color" in result
    assert "mark1_background" in result
    assert "macos_titlebar_color" in result
    assert "#23438E" in result  # blue_dim for active tab

def test_kitty_tab_text_meets_aa():
    """Active and inactive tab titles are text: they need 4.5:1 on their tab colour."""
    from hanji_palette.validate import contrast_ratio
    palette = load_palette()
    for mode in ("dark", "light"):
        conf = dict(l.split(None, 1) for l in generate_kitty(palette, mode).splitlines()
                    if l and not l.startswith("#") and len(l.split(None, 1)) == 2)
        for tab in ("active", "inactive"):
            fg, bg = conf[f"{tab}_tab_foreground"], conf[f"{tab}_tab_background"]
            assert contrast_ratio(fg, bg) >= 4.5, (mode, tab, fg, bg, contrast_ratio(fg, bg))

def test_generate_kitty_light():
    palette = load_palette()
    result = generate_kitty(palette, "light")
    assert "Hanji Light" in result

def test_generate_yazi_dark():
    palette = load_palette()
    result = generate_yazi(palette, "dark")
    assert "[mgr]" in result
    assert "[status]" in result
    assert "marker_copied" in result
    assert "mode_normal" in result

def test_generate_yazi_light():
    palette = load_palette()
    result = generate_yazi(palette, "light")
    assert "Hanji Light" in result

def test_generate_slack_dark():
    palette = load_palette()
    result = generate_slack(palette, "dark")
    assert "Slack" in result
    # Should have 8 comma-separated hex values on the last non-empty line
    lines = [l for l in result.strip().splitlines() if not l.startswith("#")]
    assert len(lines) == 1
    values = lines[0].split(",")
    assert len(values) == 8

def test_generate_slack_light():
    palette = load_palette()
    result = generate_slack(palette, "light")
    assert "Hanji Light" in result


def test_generate_css_tokens():
    palette = load_palette()
    result = generate_css(palette)
    assert ":root {" in result
    assert '[data-theme="light"]' in result
    assert "--hanji-blue: #23438E" in result
    assert "--bg-primary: #1E1C1A" in result
    assert "--text-primary: #DCD8D4" in result
    assert "--accent:" in result
    assert "--chart-1:" in result
    assert "--ease-out-expo:" in result
    assert "rgba(" in result
    assert "--bg-primary: #F3EDDF" in result  # light override


def test_generate_safari_dark():
    palette = load_palette()
    result = generate_safari(palette, "dark")
    assert "color-scheme: dark" in result
    assert "!important" in result
    assert "#1E1C1A" in result
    assert "#DCD8D4" in result
    assert "::-webkit-scrollbar" in result
    assert "::selection" in result


def test_generate_safari_light():
    palette = load_palette()
    result = generate_safari(palette, "light")
    assert "color-scheme: light" in result
    assert "#F3EDDF" in result


def test_generate_mplstyle_light():
    palette = load_palette()
    from hanji_palette.generators.mplstyle import generate_mplstyle
    result = generate_mplstyle(palette, "light")
    assert "axes.prop_cycle" in result
    assert "#23438E" in result  # blue chart base
    for surface in ("axes.facecolor", "figure.facecolor", "legend.facecolor", "savefig.facecolor"):
        assert f'{surface}: "#F3EDDF"' in result


def test_generate_mplstyle_dark():
    palette = load_palette()
    from hanji_palette.generators.mplstyle import generate_mplstyle
    result = generate_mplstyle(palette, "dark")
    assert "axes.prop_cycle" in result
    assert "#1E1C1A" in result  # dark bg


# ── Ghostty ─────────────────────────────────────────────────
from hanji_palette.generators.ghostty import generate_ghostty


def _ghostty_pairs(text):
    return [tuple(part.strip() for part in line.split("=", 1))
            for line in text.splitlines() if line and not line.startswith("#")]


def test_generate_ghostty_dark():
    palette = load_palette()
    result = generate_ghostty(palette, "dark")
    pairs = dict(p for p in _ghostty_pairs(result) if p[0] != "palette")
    assert "Hanji Dark" in result
    assert pairs["background"] == "#1e1c1a"
    assert pairs["foreground"] == "#dcd8d4"
    assert pairs["selection-background"] == "#2e4c7a"
    assert pairs["split-divider-color"] == "#3e3a38"
    palette_lines = [v for k, v in _ghostty_pairs(result) if k == "palette"]
    assert len(palette_lines) == 16
    assert palette_lines[0] == "0=#161412"
    assert palette_lines[15] == "15=#dcd8d4"


def test_generate_ghostty_light():
    palette = load_palette()
    result = generate_ghostty(palette, "light")
    pairs = dict(p for p in _ghostty_pairs(result) if p[0] != "palette")
    assert "Hanji Light" in result
    assert pairs["background"] == "#f3eddf"
    assert pairs["cursor-text"] == "#f3eddf"
    palette_lines = [v for k, v in _ghostty_pairs(result) if k == "palette"]
    assert "3=#7a4e02" in palette_lines  # ANSI yellow readable on ivory & bg_dim


# ── herdr ───────────────────────────────────────────────────
import tomllib
from hanji_palette.generators.herdr import HERDR_TOKENS, generate_herdr

HEX = __import__("re").compile(r"^#[0-9A-F]{6}$")


def test_herdr_token_set():
    assert len(HERDR_TOKENS) == 19
    assert {"accent", "panel_bg", "text", "peach"} <= set(HERDR_TOKENS)


def test_generate_herdr_auto_switch():
    palette = load_palette()
    cfg = tomllib.loads(generate_herdr(palette))
    theme = cfg["theme"]
    assert theme["auto_switch"] is True
    assert theme["dark_name"] == "catppuccin"
    assert theme["light_name"] == "catppuccin-latte"
    for mode in ("dark", "light"):
        tokens = theme["custom"][mode]
        assert set(tokens) == set(HERDR_TOKENS)
        assert tokens["panel_bg"] == "reset"
        assert all(HEX.match(v) for k, v in tokens.items() if k != "panel_bg")
    assert theme["custom"]["dark"]["text"] == "#DCD8D4"
    assert theme["custom"]["dark"]["accent"] == "#FEA413"
    assert theme["custom"]["light"]["text"] == "#1B1916"
    assert theme["custom"]["light"]["accent"] == "#23438E"


def test_generate_herdr_fixed_light():
    palette = load_palette()
    cfg = tomllib.loads(generate_herdr(palette, "light"))
    theme = cfg["theme"]
    assert theme["name"] == "catppuccin-latte"
    assert "auto_switch" not in theme
    assert set(theme["custom"]) == set(HERDR_TOKENS)
    assert theme["custom"]["peach"] == "#7A4E02"  # warning tone, AA on ivory & bg_dim


# ── tmux / Starship ─────────────────────────────────────────
from hanji_palette.generators.tmux import generate_tmux
from hanji_palette.generators.starship import generate_starship


def test_generate_tmux():
    palette = load_palette()
    for mode in ("dark", "light"):
        out = generate_tmux(palette, mode)
        assert f"#[fg={palette[mode]['blue']},bold]#S" in out
        assert f"#[fg={palette[mode]['orange']},bold] #W" in out


def _tmux_options(conf, *before: str) -> dict:
    """Source conf in a throwaway tmux server (no user tmux.conf); return status options."""
    import shutil, subprocess, uuid
    import pytest
    if not shutil.which("tmux"):
        pytest.skip("tmux not installed")
    sock = f"hanji-test-{uuid.uuid4().hex[:8]}"
    cmd = ["tmux", "-L", sock, "-f", "/dev/null", "new-session", "-d"]
    for c in before:
        cmd += [";", *c.split(" ", 3)]
    cmd += [";", "source-file", str(conf)]
    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        get = lambda o: subprocess.run(["tmux", "-L", sock, "show", "-gv", o],
                                       check=True, capture_output=True, text=True).stdout.strip()
        return {o: get(o) for o in ("status-left", "status-right")}
    finally:
        subprocess.run(["tmux", "-L", sock, "kill-server"], capture_output=True)


def test_tmux_theme_keeps_user_status_and_needs_no_gitmux(tmp_path):
    """The theme colours the bar; it must not blank status-right or call a personal gitmux setup."""
    palette = load_palette()
    for mode in ("dark", "light"):
        conf = tmp_path / f"hanji-{mode}.tmux.conf"
        conf.write_text(generate_tmux(palette, mode))
        bare = tmp_path / "empty.conf"
        bare.write_text("")
        default_right = _tmux_options(bare)["status-right"]
        opts = _tmux_options(conf)
        assert "gitmux" not in opts["status-left"]
        assert "$HOME" not in conf.read_text()
        assert opts["status-right"] == default_right


def test_tmux_theme_adds_gitmux_only_when_asked(tmp_path):
    palette = load_palette()
    conf = tmp_path / "hanji-dark.tmux.conf"
    conf.write_text(generate_tmux(palette, "dark"))
    opts = _tmux_options(conf, "set -g @hanji-gitmux /tmp/gitmux.yml")
    # tmux expands #{@hanji-gitmux} inside #() when it draws the bar
    assert "#(gitmux -cfg #{@hanji-gitmux})" in opts["status-left"]
    assert opts["status-left"].startswith(f"#[fg={palette['dark']['blue']},bold]#S")


def test_generate_starship():
    palette = load_palette()
    for mode in ("dark", "light"):
        cfg = tomllib.loads(generate_starship(palette, mode))
        assert cfg["palette"] == f"hanji-{mode}"
        pal = cfg["palettes"][f"hanji-{mode}"]
        assert pal["blue"] == palette[mode]["blue"]
        assert pal["orange"] == palette[mode]["orange"]
        assert pal["bg"] == palette[mode]["bg"]



# ── Pi coding agent ─────────────────────────────────────────
from hanji_palette.generators.pi import PI_COLOR_ROLES, PI_TEXT_BACKGROUNDS, generate_pi, pi_theme
from hanji_palette.validate import contrast_ratio
import json

PI_TOP_LEVEL = {"$schema", "name", "appearance", "vars", "colors", "export"}


def _pi_resolved(theme_obj: dict) -> dict:
    """Every colour role as #RRGGBB, following var references the way Pi does."""
    vars_ = theme_obj["vars"]
    return {role: vars_.get(value, value) for role, value in theme_obj["colors"].items()}


def test_pi_theme_shape():
    palette = load_palette()
    for mode in ("dark", "light"):
        obj = json.loads(generate_pi(palette, mode))
        assert set(obj) <= PI_TOP_LEVEL  # Pi rejects any other top-level key
        assert obj["name"] == f"hanji-{mode}" and "/" not in obj["name"]
        assert obj["appearance"] == mode
        assert set(obj["colors"]) == set(PI_COLOR_ROLES)
        assert set(obj["export"]) == {"pageBg", "cardBg", "infoBg"}


def test_pi_every_role_resolves_to_hex():
    palette = load_palette()
    for mode in ("dark", "light"):
        resolved = _pi_resolved(pi_theme(palette, mode))
        bad = {k: v for k, v in resolved.items() if not HEX.match(v.upper())}
        assert not bad, bad


def test_pi_text_contrast_on_every_panel():
    palette = load_palette()
    for mode in ("dark", "light"):
        obj = pi_theme(palette, mode)
        c = _pi_resolved(obj)
        for bg_role in PI_TEXT_BACKGROUNDS:
            for fg_role in ("text", "muted"):
                ratio = contrast_ratio(c[fg_role], c[bg_role])
                assert ratio >= 4.5, (mode, fg_role, bg_role, round(ratio, 2))
        assert contrast_ratio(c["text"], obj["vars"]["bg"]) >= 4.5


def test_pi_accent_follows_the_heading_ring():
    palette = load_palette()
    assert pi_theme(palette, "dark")["vars"]["accent"] == "#FEA413"
    assert pi_theme(palette, "light")["vars"]["accent"] == "#23438E"


# ── LaTeX (latex-hanji) ─────────────────────────────────────
def test_generate_latex_header_and_options():
    from hanji_palette.generators.latex import generate_latex
    out = generate_latex(load_palette())
    assert out.startswith("% Generated by hanji-palette")
    assert "\\ProvidesPackage{hanji-colors}" in out
    for opt in ("light", "dark", "print"):
        assert f"\\DeclareOption{{{opt}}}" in out


def test_generate_latex_role_values():
    from hanji_palette.generators.latex import generate_latex
    out = generate_latex(load_palette())
    assert "{hanjiPage}{HTML}{F3EDDF}" in out          # light page
    assert "{hanjiPage}{HTML}{1E1C1A}" in out          # dark page
    assert "{hanjiPage}{HTML}{FFFFFF}" in out          # print page
    assert "{hanjiAccent}{HTML}{B74725}" in out        # light accent
    assert "{hanjiAccent}{HTML}{D9B37A}" in out        # dark accent
    assert "{hanjiOrangeOnSurface}{HTML}{7A4E02}" in out
    assert "{hanjiMagentaOnSurface}{HTML}{BB8EDA}" in out  # dark: base magenta is 4.29:1 on bg_dim
    assert "{hanjiChartF}" in out


def test_generate_all_writes_latex(tmp_path):
    from hanji_palette.generators import generate_all
    generate_all(load_palette(), tmp_path)
    assert (tmp_path / "latex-hanji" / "hanji-colors.sty").read_text().startswith("% Generated")


def test_generate_all_writes_emacs_themes_into_their_own_checkout(tmp_path):
    """The Emacs themes live in the emacs-hanji repository, checked out next to this one."""
    from hanji_palette.generators import generate_all
    suite, emacs = tmp_path / "colorscheme-hanji", tmp_path / "emacs-hanji"
    suite.mkdir()
    emacs.mkdir()
    generate_all(load_palette(), suite)
    for theme in ("dark", "light"):
        text = (emacs / f"hanji-{theme}-theme.el").read_text()
        assert text.startswith(f";;; hanji-{theme}-theme.el")
    assert not (suite / "emacs-hanji").exists()


def test_generate_all_skips_emacs_without_a_checkout(tmp_path, capsys):
    """With no emacs-hanji checkout next to this one, generate says so and creates nothing."""
    from hanji_palette.generators import generate_all
    suite = tmp_path / "colorscheme-hanji"
    suite.mkdir()
    generate_all(load_palette(), suite)
    assert not (tmp_path / "emacs-hanji").exists()
    assert not (suite / "emacs-hanji").exists()
    assert f"Skipped emacs-hanji: no checkout at {tmp_path / 'emacs-hanji'}" in capsys.readouterr().out


def test_generated_files_never_say_brand(tmp_path):
    """The source colours are called dyes; no generated theme names a brand."""
    import re
    from hanji_palette.generators import generate_all
    suite = tmp_path / "colorscheme-hanji"
    suite.mkdir()
    (tmp_path / "emacs-hanji").mkdir()
    generate_all(load_palette(), suite)
    assert (tmp_path / "emacs-hanji" / "hanji-dark-theme.el").exists()
    hits = [str(f.relative_to(tmp_path)) for f in tmp_path.rglob("*")
            if f.is_file() and re.search(r"(?<![a-z])brand", f.read_text(errors="ignore"), re.I)]
    assert hits == []


def test_committed_files_never_say_brand():
    """Hand-written themes and docs follow the dye naming too (brand_blue included)."""
    import re, subprocess
    from pathlib import Path
    root = Path(__file__).resolve().parents[2]
    files = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=root,
                           capture_output=True, text=True, check=True).stdout.splitlines()
    hits = [f for f in files
            if not f.startswith("hanji-palette/tests/") and not f.endswith(".lock")
            and re.search(r"(?<![a-z])brand", (root / f).read_text(errors="ignore"), re.I)]
    assert hits == []


def test_generate_mplstyle_saves_transparent_figures():
    """Saved charts take the colour of the page they land on, light or dark."""
    palette = load_palette()
    from hanji_palette.generators.mplstyle import generate_mplstyle
    for theme in ("light", "dark"):
        assert "savefig.transparent: True" in generate_mplstyle(palette, theme)


def test_yazi_theme_uses_mgr_section():
    """Yazi 25.2+ reads the file-manager colours from [mgr]; [manager] is ignored (26.9.1)."""
    from hanji_palette.generators.yazi import generate_yazi
    palette = load_palette()
    for mode in ("dark", "light"):
        cfg = tomllib.loads(generate_yazi(palette, mode))
        assert "mgr" in cfg and "manager" not in cfg


def test_yazi_badges_and_progress_bars_meet_aa():
    from hanji_palette.generators.yazi import generate_yazi
    from hanji_palette.validate import contrast_ratio
    palette = load_palette()
    for mode in ("dark", "light"):
        cfg = tomllib.loads(generate_yazi(palette, mode))
        for section, key in (
            ("mgr", "tab_active"), ("mgr", "count_copied"), ("mgr", "count_cut"), ("mgr", "count_selected"),
            ("status", "mode_normal"), ("status", "mode_select"), ("status", "mode_unset"),
            ("status", "progress_normal"), ("status", "progress_error"),
        ):
            style = cfg[section][key]
            ratio = contrast_ratio(style["fg"], style["bg"])
            assert ratio >= 4.5, (mode, section, key, style, round(ratio, 2))


# ── Claude Code ─────────────────────────────────────────────
from hanji_palette.generators.claude_code import generate_claude_code

# Token names documented at https://code.claude.com/docs/en/terminal-config ("Create a custom theme")
CLAUDE_CODE_TOKENS = [
    "claude", "text", "inverseText", "inactive", "subtle", "suggestion", "permission", "remember",
    "success", "error", "warning", "merged",
    "promptBorder", "planMode", "autoAccept", "bashBorder", "ide", "fastMode", "effortUltra",
    "diffAdded", "diffRemoved", "diffAddedDimmed", "diffRemovedDimmed", "diffAddedWord", "diffRemovedWord",
    "userMessageBackground", "userMessageBackgroundHover", "bashMessageBackgroundColor",
    "memoryBackgroundColor", "selectionBg", "composerSidebarBackground",
    "rate_limit_fill", "rate_limit_empty", "briefLabelYou", "briefLabelClaude",
    "claudeShimmer", "warningShimmer", "permissionShimmer", "promptBorderShimmer", "inactiveShimmer",
    "fastModeShimmer",
] + [f"{c}_FOR_SUBAGENTS_ONLY" for c in ("red", "blue", "green", "yellow", "purple", "orange", "pink", "cyan")] \
  + [f"rainbow_{c}{s}" for c in ("red", "orange", "yellow", "green", "blue", "indigo", "violet") for s in ("", "_shimmer")]


def test_claude_code_theme_uses_the_native_custom_theme_format():
    import re
    """Claude Code reads ~/.claude/themes/<slug>.json as {name, base, overrides}."""
    palette = load_palette()
    for mode in ("dark", "light"):
        theme = json.loads(generate_claude_code(palette, mode))
        assert set(theme) == {"name", "base", "overrides"}
        assert theme["base"] == mode
        assert theme["name"] == f"Hanji {mode.capitalize()}"
        missing = [t for t in CLAUDE_CODE_TOKENS if t not in theme["overrides"]]
        assert not missing, missing
        assert all(re.fullmatch(r"#[0-9A-F]{6}", v) for v in theme["overrides"].values())
        assert theme["overrides"]["text"] == palette[mode]["fg"]
        assert theme["overrides"]["claude"] == palette[mode]["orange"]


def test_generate_t3code():
    import json
    import re
    from hanji_palette.generators.t3code import ROLES, generate_t3code

    palette = load_palette()
    theme = json.loads(generate_t3code(palette))
    assert theme["name"] == "Hanji"
    assert set(theme["variants"]) == {"light", "dark"}
    assert set(ROLES["light"]) == set(ROLES["dark"])
    assert len(theme["variants"]["light"]) == 61
    for mode in ("light", "dark"):
        v = theme["variants"][mode]
        assert all(re.fullmatch(r"#[0-9a-f]{6}", c) for c in v.values())
        assert v["canvas"] == palette[mode]["bg"].lower()
        assert v["text"] == palette[mode]["fg"].lower()
    # The CSS must not load files, which T3 Code refuses.
    assert "@import" not in theme["css"] and "url(" not in theme["css"]
    assert len(theme["css"]) < 100_000


def _contrast(a, b):
    def lum(h):
        c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

    lo, hi = sorted((lum(a), lum(b)))
    return (hi + 0.05) / (lo + 0.05)


def test_t3code_status_text_is_readable_on_tinted_banners():
    """T3 Code draws *Foreground as text on *Surface and on faint tints, not on the solid colour."""
    import json
    from hanji_palette.generators.t3code import generate_t3code

    theme = json.loads(generate_t3code(load_palette()))
    for mode in ("light", "dark"):
        v = theme["variants"][mode]
        for status in ("error", "warning", "update"):
            for background in (f"{status}Surface", "canvas", "surfaceRaised"):
                ratio = _contrast(v[f"{status}Foreground"], v[background])
                assert ratio >= 4.5, f"{mode} {status}Foreground on {background}: {ratio:.2f}"
