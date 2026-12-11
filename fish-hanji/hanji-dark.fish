#!/usr/bin/env fish
# Hanji Dark — fish shell color theme
# Source this file (e.g. from ~/.config/fish/config.fish): source /path/to/hanji-dark.fish
# Colours apply to the current session (set -g); nothing is saved to fish_variables.

# Syntax highlighting
set -g fish_color_normal DCD8D4
set -g fish_color_command 3A9BA5
set -g fish_color_keyword 5C8CFF
set -g fish_color_quote 3DDC84
set -g fish_color_redirection B6B0AC
set -g fish_color_end FEA413
set -g fish_color_error FF5C5C
set -g fish_color_param A274C3
set -g fish_color_comment 8D847B
set -g fish_color_selection --background=3E3A38
set -g fish_color_search_match --background=2E4C7A
set -g fish_color_operator E8C55A
set -g fish_color_escape FEA413
set -g fish_color_autosuggestion 8D847B
set -g fish_color_cancel FF5C5C
set -g fish_color_cwd 5C8CFF
set -g fish_color_user 3DDC84
set -g fish_color_host 3A9BA5
set -g fish_color_valid_path --underline

# Pager
set -g fish_pager_color_progress B6B0AC
set -g fish_pager_color_prefix 3A9BA5 --bold
set -g fish_pager_color_completion DCD8D4
set -g fish_pager_color_description 8D847B
set -g fish_pager_color_selected_background --background=3E3A38
