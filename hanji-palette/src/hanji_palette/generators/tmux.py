"""Generate tmux color scheme files."""


def generate_tmux(palette: dict, theme: str) -> str:
    """Generate tmux-hanji/hanji-{dark,light}.tmux.conf."""
    t = palette[theme]
    dye = palette["dye"]
    name = "Dark" if theme == "dark" else "Light"
    gitmux_fg = t["fg_muted"] if theme == "light" else dye["gray"]

    return f"""# Hanji {name} — tmux color scheme
# Source this from your tmux.conf: source-file /path/to/hanji-{theme}.tmux.conf

# Status bar: session name on the left; status-right is left to your tmux.conf
set -g status-style 'bg=default'
set -g status-left "#[fg={t["blue"]},bold]#S"

# Optional gitmux segment: set -g @hanji-gitmux /path/to/gitmux.yml before loading
%if "#{{@hanji-gitmux}}"
set -ga status-left " #[fg={gitmux_fg},nobold]#(gitmux -cfg #{{@hanji-gitmux}})"
%endif

# Window list
set -g window-status-current-format '#[fg={t["orange"]},bold] #W'
set -g window-status-format '  #[fg={t["fg_muted"]}]#W'

# Pane borders
set -g pane-active-border-style 'fg={t["blue"]},bg=default'
set -g pane-border-style 'fg={t["border"]},bg=default'

# Messages
set -g message-command-style bg=default,fg={t["orange"]}
set -g message-style bg=default,fg={t["orange"]}
set -g mode-style bg={t["selection"]},fg={t["fg"]}

# Selection / copy mode
set -g copy-mode-match-style bg={t["bg_hl"]},fg={t["fg"]}
set -g copy-mode-current-match-style bg={t["orange"]},fg={t["bg"]}

# Clock
set -g clock-mode-colour '{t["blue"]}'
"""
