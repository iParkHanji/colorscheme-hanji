#!/usr/bin/env fish
# Hanji Light — fish shell color theme
# Source this file (e.g. from ~/.config/fish/config.fish): source /path/to/hanji-light.fish
# Colours apply to the current session (set -g); nothing is saved to fish_variables.

# Syntax highlighting
set -g fish_color_normal 1B1916
set -g fish_color_command 27757D
set -g fish_color_keyword 23438E
set -g fish_color_quote 247B2B
set -g fish_color_redirection 3A3733
set -g fish_color_end 956003
set -g fish_color_error C4181F
set -g fish_color_param 7A4FA0
set -g fish_color_comment 6E6A63
set -g fish_color_selection --background=D6D2C6
set -g fish_color_search_match --background=D6E3F3
set -g fish_color_operator 816915
set -g fish_color_escape 956003
set -g fish_color_autosuggestion 6E6A63
set -g fish_color_cancel C4181F
set -g fish_color_cwd 23438E
set -g fish_color_user 247B2B
set -g fish_color_host 27757D
set -g fish_color_valid_path --underline

# Pager
set -g fish_pager_color_progress 3A3733
set -g fish_pager_color_prefix 27757D --bold
set -g fish_pager_color_completion 1B1916
set -g fish_pager_color_description 6E6A63
set -g fish_pager_color_selected_background --background=D6D2C6
