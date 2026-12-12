from pathlib import Path

# Tools with their own repository, checked out next to this one rather than inside it.
OWN_REPOSITORY = {"emacs-hanji"}


def tool_dir(output_dir: Path, repo_name: str) -> Path:
    """The folder that holds a tool's files: inside output_dir, or beside it for a tool
    with its own repository."""
    return (output_dir.parent if repo_name in OWN_REPOSITORY else output_dir) / repo_name


def generate_all(palette: dict, output_dir: Path):
    from .bat import generate_bat
    from .delta import generate_delta
    from .lazygit import generate_lazygit
    from .fzf import generate_fzf
    from .lsd import generate_lsd
    from .fish import generate_fish
    from .chrome import generate_chrome
    from .raycast import generate_raycast
    from .kitty import generate_kitty
    from .yazi import generate_yazi
    from .slack import generate_slack
    from .css import generate_css
    from .safari import generate_safari
    from .vhs import generate_vhs
    from .nvim import generate_nvim
    from .emacs import generate_emacs_theme
    from .claude_code import generate_claude_code
    from .mplstyle import generate_mplstyle
    from .cmux import generate_cmux
    from .ghostty import generate_ghostty
    from .herdr import generate_herdr
    from .pi import generate_pi
    from .wezterm import generate_wezterm, generate_wezterm_lua
    from .tmux import generate_tmux
    from .starship import generate_starship
    from .latex import generate_latex
    from .xcode import generate_xcode
    from .terminal import generate_terminal
    from .colorlist import generate_colorlist
    from .office import generate_office
    from .blender import generate_blender
    from .t3code import generate_t3code

    generators = {
        "t3code-hanji": [
            ("hanji.json", lambda: generate_t3code(palette)),
        ],
        "blender-hanji": [
            ("Hanji_Dark.xml", lambda: generate_blender(palette, "dark")),
            ("Hanji_Light.xml", lambda: generate_blender(palette, "light")),
        ],
        "office-hanji": [
            ("Hanji.xml", lambda: generate_office(palette)),
        ],
        "colorlist-hanji": [
            ("Hanji Dark.clr", lambda: generate_colorlist(palette, "dark")),
            ("Hanji Light.clr", lambda: generate_colorlist(palette, "light")),
        ],
        "xcode-hanji": [
            ("Hanji Dark.xccolortheme", lambda: generate_xcode(palette, "dark")),
            ("Hanji Light.xccolortheme", lambda: generate_xcode(palette, "light")),
        ],
        "terminal-hanji": [
            ("Hanji Dark.terminal", lambda: generate_terminal(palette, "dark")),
            ("Hanji Light.terminal", lambda: generate_terminal(palette, "light")),
        ],
        "wezterm-hanji": [
            ("colors/hanji-dark.toml", lambda: generate_wezterm(palette, "dark")),
            ("colors/hanji-light.toml", lambda: generate_wezterm(palette, "light")),
            ("hanji.lua", lambda: generate_wezterm_lua(palette)),
        ],
        "tmux-hanji": [
            ("hanji-dark.tmux.conf", lambda: generate_tmux(palette, "dark")),
            ("hanji-light.tmux.conf", lambda: generate_tmux(palette, "light")),
        ],
        "starship-hanji": [
            ("hanji-dark.toml", lambda: generate_starship(palette, "dark")),
            ("hanji-light.toml", lambda: generate_starship(palette, "light")),
        ],
        "nvim-hanji": [
            ("lua/hanji/palette.lua", lambda: generate_nvim(palette)),
        ],
        "emacs-hanji": [
            ("hanji-dark-theme.el", lambda: generate_emacs_theme(palette, "dark")),
            ("hanji-light-theme.el", lambda: generate_emacs_theme(palette, "light")),
        ],
        "bat-hanji": [
            ("hanji-dark.tmTheme", lambda: generate_bat(palette, "dark")),
            ("hanji-light.tmTheme", lambda: generate_bat(palette, "light")),
        ],
        "delta-hanji": [
            ("hanji.gitconfig", lambda: generate_delta(palette)),
        ],
        "lazygit-hanji": [
            ("hanji-dark.yml", lambda: generate_lazygit(palette, "dark")),
            ("hanji-light.yml", lambda: generate_lazygit(palette, "light")),
        ],
        "fzf-hanji": [
            ("hanji-dark.sh", lambda: generate_fzf(palette, "dark")),
            ("hanji-light.sh", lambda: generate_fzf(palette, "light")),
        ],
        "lsd-hanji": [
            ("hanji-dark.yaml", lambda: generate_lsd(palette, "dark")),
            ("hanji-light.yaml", lambda: generate_lsd(palette, "light")),
        ],
        "fish-hanji": [
            ("hanji-dark.fish", lambda: generate_fish(palette, "dark")),
            ("hanji-light.fish", lambda: generate_fish(palette, "light")),
        ],
        "chrome-hanji": [
            ("hanji-dark/manifest.json", lambda: generate_chrome(palette, "dark")),
            ("hanji-light/manifest.json", lambda: generate_chrome(palette, "light")),
        ],
        "raycast-hanji": [
            ("hanji-dark.json", lambda: generate_raycast(palette, "dark")),
            ("hanji-light.json", lambda: generate_raycast(palette, "light")),
        ],
        "kitty-hanji": [
            ("hanji-dark.conf", lambda: generate_kitty(palette, "dark")),
            ("hanji-light.conf", lambda: generate_kitty(palette, "light")),
        ],
        "yazi-hanji": [
            ("hanji-dark.toml", lambda: generate_yazi(palette, "dark")),
            ("hanji-light.toml", lambda: generate_yazi(palette, "light")),
        ],
        "slack-hanji": [
            ("hanji-dark.txt", lambda: generate_slack(palette, "dark")),
            ("hanji-light.txt", lambda: generate_slack(palette, "light")),
        ],
        "css-hanji": [
            ("hanji-tokens.css", lambda: generate_css(palette)),
            ("hanji-safari-dark.css", lambda: generate_safari(palette, "dark")),
            ("hanji-safari-light.css", lambda: generate_safari(palette, "light")),
        ],
        "vhs-hanji": [
            ("hanji-dark.json", lambda: generate_vhs(palette, "dark")),
            ("hanji-light.json", lambda: generate_vhs(palette, "light")),
        ],
        "claude-code-hanji": [
            ("hanji-dark.json", lambda: generate_claude_code(palette, "dark")),
            ("hanji-light.json", lambda: generate_claude_code(palette, "light")),
        ],
        "mplstyle-hanji": [
            ("hanji-light.mplstyle", lambda: generate_mplstyle(palette, "light")),
            ("hanji-dark.mplstyle", lambda: generate_mplstyle(palette, "dark")),
            ("src/hanji_mplstyle/hanji-light.mplstyle", lambda: generate_mplstyle(palette, "light")),
            ("src/hanji_mplstyle/hanji-dark.mplstyle", lambda: generate_mplstyle(palette, "dark")),
        ],
        "cmux-hanji": [
            ("hanji-dark", lambda: generate_cmux(palette, "dark")),
            ("hanji-light", lambda: generate_cmux(palette, "light")),
        ],
        "ghostty-hanji": [
            ("hanji-dark", lambda: generate_ghostty(palette, "dark")),
            ("hanji-light", lambda: generate_ghostty(palette, "light")),
        ],
        "herdr-hanji": [
            ("hanji.toml", lambda: generate_herdr(palette)),
            ("hanji-dark.toml", lambda: generate_herdr(palette, "dark")),
            ("hanji-light.toml", lambda: generate_herdr(palette, "light")),
        ],
        "latex-hanji": [
            ("hanji-colors.sty", lambda: generate_latex(palette)),
        ],
        "pi-hanji": [
            ("hanji-dark.json", lambda: generate_pi(palette, "dark")),
            ("hanji-light.json", lambda: generate_pi(palette, "light")),
        ],
    }

    for repo_name, files in generators.items():
        repo_dir = tool_dir(output_dir, repo_name)
        if repo_name in OWN_REPOSITORY and not repo_dir.is_dir():
            print(f"  Skipped {repo_name}: no checkout at {repo_dir}")
            continue
        repo_dir.mkdir(parents=True, exist_ok=True)
        for filename, gen_func in files:
            path = repo_dir / filename
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(gen_func())
            print(f"  Generated {path}")
