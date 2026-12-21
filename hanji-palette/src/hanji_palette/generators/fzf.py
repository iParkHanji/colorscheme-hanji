"""Generate fzf color configuration from the hanji palette."""


def generate_fzf(palette: dict, theme: str) -> str:
    """Generate a shell script that sets FZF_DEFAULT_OPTS colors."""
    t = palette[theme]
    name = "Dark" if theme == "dark" else "Light"
    # Selected-row match highlight sits on bg_hl: bright green is AA on dark
    # (#3E3A38) but only 1.92:1 on light (#D6D2C6), so light uses green_dim (5.32:1).
    hl_selected = t["green_bright"] if theme == "dark" else t["green_dim"]
    return f"""#!/bin/sh
# Hanji {name} — fzf color configuration
# Source this file or copy the export line to your shell rc

export FZF_DEFAULT_OPTS="$FZF_DEFAULT_OPTS \\
  --color=fg:{t['fg']},bg:{t['bg']},hl:{t['green']} \\
  --color=fg+:{t['fg']},bg+:{t['bg_hl']},hl+:{hl_selected} \\
  --color=prompt:{t['blue']},pointer:{t['blue']},marker:{t['orange']} \\
  --color=spinner:{t['magenta']},info:{t['fg_muted']},header:{t['fg_dim']} \\
  --color=border:{t['border']},label:{t['fg_dim']},separator:{t['border']} \\
  --color=gutter:{t['bg']}"
"""
