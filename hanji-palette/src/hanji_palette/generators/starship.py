"""Generate Starship prompt palette files."""


def status_colors(palette: dict, theme: str) -> dict[str, str]:
    """Named colours for prompts and status bars (Starship, WezTerm hanji.lua)."""
    t = palette[theme]
    return {
        "blue": t["blue"],
        "blue_dim": t["blue_dim"],
        "red": t["red"],
        "green": t["green"],
        "orange": t["orange"],
        "magenta": t["magenta"],
        "cyan": t["cyan"],
        "yellow": t["yellow"],
        "gray": t["fg_muted"] if theme == "light" else palette["dye"]["gray"],
        "muted": t["fg_subtle"] if theme == "light" else t["fg_muted"],
        "fg": t["fg"],
        "bg": t["bg"],
    }


def generate_starship(palette: dict, theme: str) -> str:
    """Generate starship-hanji/hanji-{dark,light}.toml."""
    name = "Dark" if theme == "dark" else "Light"
    colors = "\n".join(f'{k} = "{v}"' for k, v in status_colors(palette, theme).items())

    return f"""# Hanji {name} palette for Starship prompt
# Usage: merge this into ~/.config/starship.toml and set `palette = "hanji-{theme}"`

palette = "hanji-{theme}"

[palettes.hanji-{theme}]
{colors}

[character]
success_symbol = "[](green)"
error_symbol = "[󰩈](red)"

[directory]
style = "blue bold"

[username]
style_user = "orange bold"
style_root = "red bold"
format = "[$user]($style)@"

[hostname]
ssh_only = true
ssh_symbol = " "
format = "[$ssh_symbol$hostname]($style) in "
style = "green bold"

[shell]
disabled = false
format = " [$indicator]($style) "
style = "blue bold"

[git_state]
disabled = false
"""
