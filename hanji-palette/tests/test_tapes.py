from pathlib import Path
from hanji_palette.capture.runner import generate_tape, TOOL_REGISTRY

# Import tapes to trigger registration
import hanji_palette.capture.tapes  # noqa: F401


def test_all_vhs_tools_have_tape_builders():
    """Every VHS-phase tool must have a registered tape builder."""
    vhs_tools = [name for name, cfg in TOOL_REGISTRY.items() if cfg["phase"] == "vhs"]
    for tool in vhs_tools:
        # Should not raise
        tape = generate_tape(tool, "dark", Path("/tmp/test"))
        assert "Set Width" in tape
        assert "Screenshot" in tape


def test_bat_tape_dark():
    tape = generate_tape("bat", "dark", Path("/tmp/test"))
    assert "bat" in tape.lower() or "BAT" in tape
    assert "showcase.py" in tape
    assert "Screenshot" in tape


def test_bat_tape_light():
    tape = generate_tape("bat", "light", Path("/tmp/test"))
    assert "Screenshot" in tape


def test_nvim_tape_has_gif():
    """Interactive tools should produce GIF output."""
    tape = generate_tape("nvim", "dark", Path("/tmp/test"))
    assert "Output" in tape
    assert ".gif" in tape


def test_lsd_tape_no_gif():
    """Non-interactive tools should not produce GIF."""
    tape = generate_tape("lsd", "dark", Path("/tmp/test"))
    assert "Output" not in tape or ".gif" not in tape


def test_terminal_tapes_use_paging_never():
    """Terminal emulator tapes must use --paging=never to avoid pager errors."""
    terminal_tools = ["cmux", "kitty", "wezterm"]
    for tool in terminal_tools:
        tape = generate_tape(tool, "dark", Path("/tmp/test"))
        assert "--paging=never" in tape, f"{tool} tape missing --paging=never"


def test_cmux_tape_dark():
    tape = generate_tape("cmux", "dark", Path("/tmp/test"))
    assert "showcase.py" in tape
    assert "Screenshot" in tape
    assert "--paging=never" in tape


def _lines(tape):
    return [ln for ln in tape.splitlines() if ln.strip()]


def test_screenshot_is_followed_by_a_frame():
    """VHS writes a Screenshot when it records the next frame; a tape that
    ends on Screenshot never writes the PNG (VHS 0.12)."""
    vhs_tools = [name for name, cfg in TOOL_REGISTRY.items() if cfg["phase"] == "vhs"]
    for tool in vhs_tools:
        lines = _lines(generate_tape(tool, "light", Path("docs")))
        last = max(i for i, ln in enumerate(lines) if ln.startswith("Screenshot"))
        assert last + 1 < len(lines) and lines[last + 1].startswith("Sleep"), tool


def test_type_with_double_quotes_uses_backticks():
    from hanji_palette.capture.runner import TapeBuilder
    tape = TapeBuilder().type('eval "$(starship init bash)"').build()
    assert 'Type `eval "$(starship init bash)"`' in tape


def test_wezterm_tape_is_unpaged_and_path_neutral():
    tape = generate_tape("wezterm", "light", Path("docs"))
    assert "--paging=never" in tape
    assert "/Users/" not in tape and "/home/" not in tape
    assert 'Screenshot "docs/light.png"' in tape
    # shows the top of the sample, not the tail
    assert "--line-range" in tape


def test_starship_tape_starts_starship_with_theme_file():
    for theme in ("dark", "light"):
        lines = _lines(generate_tape("starship", theme, Path("docs")))
        text = "\n".join(lines)
        assert f"STARSHIP_CONFIG=~/workspace/colorscheme-hanji/starship-hanji/hanji-{theme}.toml" in text
        assert "starship init bash" in text
        # setup typed while hidden, screen cleared before Show
        hide, show = lines.index("Hide"), lines.index("Show")
        assert any("clear" in ln for ln in lines[hide:show])
        assert "/Users/" not in text


def test_starship_tape_hides_cloud_account_and_has_icon_font():
    tape = generate_tape("starship", "light", Path("docs"))
    # gcloud segment would print the signed-in account email
    assert "CLOUDSDK_CONFIG=" in tape
    # Nerd Font icons (git branch, prompt symbol) need a symbols fallback
    assert "Set FontFamily" in tape and "Symbols Nerd Font Mono" in tape


# ── Captures must be reproducible and must not leak personal data ──
import os
import shutil
import subprocess

VHS_TOOLS = [n for n, c in TOOL_REGISTRY.items() if c["phase"] == "vhs"]
ENV_TOOLS = ["bat", "delta", "lazygit", "fzf", "lsd", "fish", "kitty",
             "yazi", "cmux", "nvim", "emacs", "tmux"]
CAPTURE_ENV = Path(__file__).resolve().parents[1] / "captures" / "capture-env.sh"


def test_all_tapes_are_path_neutral():
    for tool in VHS_TOOLS:
        for theme in ("dark", "light"):
            tape = generate_tape(tool, theme, Path("docs"))
            assert "/Users/" not in tape and "/home/" not in tape, (tool, theme)


def test_tapes_never_show_owner_columns():
    for tool in VHS_TOOLS:
        tape = generate_tape(tool, "light", Path("docs"))
        assert " -la" not in tape and "-l -a" not in tape, tool


def test_fish_tape_prints_only_color_variables():
    tape = generate_tape("fish", "light", Path("docs"))
    for line in tape.splitlines():
        if "set -S" in line:
            names = line.split("set -S", 1)[1].strip().strip('"').split()
            assert names and all(n.startswith("fish_color_") for n in names), line


def test_tapes_source_capture_env():
    for tool in ENV_TOOLS:
        for theme in ("dark", "light"):
            tape = generate_tape(tool, theme, Path("docs"))
            assert f"capture-env.sh {theme}" in tape, (tool, theme)


def test_default_font_has_nerd_symbols_fallback():
    from hanji_palette.capture.runner import TapeBuilder
    tape = TapeBuilder().build()
    assert "Set FontFamily" in tape and "Symbols Nerd Font Mono" in tape


def test_capture_env_builds_isolated_theme_assets(tmp_path):
    if not shutil.which("bat"):
        import pytest
        pytest.skip("bat not installed")
    env = {**os.environ, "XDG_CACHE_HOME": str(tmp_path)}
    script = (f'source "{CAPTURE_ENV}" light && '
              'bat --list-themes --color=never | grep -x hanji-light && '
              'echo "PAGER=$PAGER" && echo "YAZI=$YAZI_CONFIG_HOME" && '
              'test -f "$YAZI_CONFIG_HOME/theme.toml" && echo yazi-ok && '
              'grep -q "theme: /" "$HANJI_LSD_CONFIG" && echo lsd-ok')
    out = subprocess.run(["bash", "-c", script], env=env, capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    assert "hanji-light" in out.stdout
    assert "PAGER=cat" in out.stdout
    assert f"YAZI={tmp_path}" in out.stdout
    assert "yazi-ok" in out.stdout and "lsd-ok" in out.stdout


def test_demo_tapes_use_neutral_demo_project():
    for tool in ("fzf", "lsd", "yazi", "fish"):
        assert "cd ~/hanji-demo/project" in generate_tape(tool, "light", Path("docs")), tool


def test_nvim_tape_ignores_user_config():
    tape = generate_tape("nvim", "light", Path("docs"))
    assert "--clean" in tape and "-i NONE" in tape  # no plugins, no shada
    assert "nvim-hanji" in tape


def test_emacs_tape_puts_theme_dir_on_load_path():
    """The Emacs themes live in their own checkout, ~/workspace/emacs-hanji."""
    tape = generate_tape("emacs", "light", Path("docs"))
    assert "-L ~/workspace/emacs-hanji " in tape
    assert "colorscheme-hanji/emacs-hanji" not in tape


def test_tmux_tape_is_isolated_and_truecolor():
    tape = generate_tape("tmux", "light", Path("docs"))
    assert "-f /dev/null" in tape and "xterm-256color:RGB" in tape
    assert "bash --norc --noprofile" in tape


def test_capture_env_creates_demo_and_delta_finds_themes(tmp_path):
    if not (shutil.which("bat") and shutil.which("delta")):
        import pytest
        pytest.skip("bat/delta not installed")
    demo = tmp_path / "demo" / "project"
    env = {**os.environ, "XDG_CACHE_HOME": str(tmp_path / "cache"),
           "HANJI_DEMO_DIR": str(demo)}
    script = (f'source "{CAPTURE_ENV}" light && '
              'delta --list-syntax-themes 2>&1 | grep -c hanji-light')
    out = subprocess.run(["bash", "-c", script], env=env, capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    assert (demo / "pyproject.toml").exists() and (demo / "src" / "palette").is_dir()


def test_nvim_tape_selects_variant_through_setup():
    # hanji.load() sets background from setup({theme=...}), default dark
    for theme in ("dark", "light"):
        tape = generate_tape("nvim", theme, Path("docs"))
        assert f"setup({{theme='{theme}'}})" in tape


def test_emacs_tape_finds_modus_and_theme_dir():
    tape = generate_tape("emacs", "light", Path("docs"))
    # -Q: built-in modus-themes lives in etc/themes, not on load-path;
    # load-theme searches custom-theme-load-path
    assert '"themes" data-directory' in tape
    assert "custom-theme-load-path" in tape


def test_git_tapes_use_demo_repo_not_this_repo():
    # lazygit/starship show the repo name, branch and commit log: use the
    # neutral demo repo, never this monorepo (its history has old names).
    for tool in ("lazygit", "starship"):
        for theme in ("dark", "light"):
            tape = generate_tape(tool, theme, Path("docs"))
            assert "cd ~/hanji-demo/project" in tape, (tool, theme)
            assert "hanji-palette &&" not in tape and "cd ~/workspace/colorscheme-hanji/hanji-palette" not in tape


def test_demo_project_is_git_repo_with_neutral_history(tmp_path):
    demo = tmp_path / "project"
    setup = CAPTURE_ENV.parent / "setup-demo.sh"
    out = subprocess.run(["sh", str(setup)], env={**os.environ, "HANJI_DEMO_DIR": str(demo)},
                         capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    log = subprocess.run(["git", "-C", str(demo), "log", "--format=%an <%ae>|%s"],
                         capture_output=True, text=True, check=True).stdout.strip().splitlines()
    assert len(log) >= 3
    assert all(line.startswith("demo <demo@example.invalid>|") for line in log), log
    status = subprocess.run(["git", "-C", str(demo), "status", "--porcelain"],
                            capture_output=True, text=True, check=True).stdout
    assert status.strip(), "a pending change gives lazygit's files panel something to show"
