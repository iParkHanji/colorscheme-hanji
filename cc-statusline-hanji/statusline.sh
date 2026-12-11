#!/bin/bash
# Claude Code status line — hanji colorscheme
# Input: JSON via stdin

input=$(cat)

# --- fields from JSON ---
cwd=$(echo "$input"      | jq -r '.workspace.current_dir // .cwd // ""')
model=$(echo "$input"    | jq -r '.model.display_name // ""')
remaining=$(echo "$input" | jq -r '.context_window.remaining_percentage // empty')
cost=$(echo "$input"     | jq -r '.cost.total_cost_usd // empty')
vim_mode=$(echo "$input" | jq -r '.vim.mode // empty')

# --- terminal ANSI colors (hanji-dark / hanji-light terminal themes) ---
# ANSI indices, not 24-bit hex: the terminal's hanji theme supplies the colour,
# so the line follows light/dark switching and stays AA on both backgrounds.
#                                     hanji-dark  hanji-light
c_red="\033[31m"      # ANSI 1        #FF5C5C     #C4181F
c_green="\033[32m"    # ANSI 2        #3DDC84     #247B2B
c_orange="\033[33m"   # ANSI 3        #FEA413     #956003
c_blue="\033[34m"     # ANSI 4        #5C8CFF     #23438E
c_magenta="\033[35m"  # ANSI 5        #A274C3     #7A4FA0
c_cyan="\033[36m"     # ANSI 6        #3A9BA5     #27757D
c_dim="\033[90m"      # ANSI 8        #8D847B     #6E6A63
c_reset="\033[0m"

# --- display path: shorten $HOME to ~ ---
case "$cwd" in
    "$HOME"*) display_path="~${cwd#"$HOME"}" ;;
    *) display_path="$cwd" ;;
esac

# --- git branch + worktree ---
branch=""
worktree=""
if [ -n "$cwd" ] && git -C "$cwd" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    branch=$(git -C "$cwd" -c core.hooksPath=/dev/null symbolic-ref --short HEAD 2>/dev/null \
             || git -C "$cwd" rev-parse --short HEAD 2>/dev/null)
    gitdir=$(git -C "$cwd" rev-parse --git-dir 2>/dev/null)
    commondir=$(git -C "$cwd" rev-parse --git-common-dir 2>/dev/null)
    if [ -n "$gitdir" ] && [ -n "$commondir" ] && [ "$gitdir" != "$commondir" ]; then
        worktree=" wt"
    fi
fi

# --- context remaining (color by threshold) ---
ctx_part=""
if [ -n "$remaining" ]; then
    pct=$(printf "%.0f" "$remaining")
    if [ "$pct" -le 10 ]; then
        ctx_part=" ${c_red}${pct}%${c_reset}"
    elif [ "$pct" -le 30 ]; then
        ctx_part=" ${c_orange}${pct}%${c_reset}"
    else
        ctx_part=" ${c_green}${pct}%${c_reset}"
    fi
fi

# --- cost ---
cost_part=""
if [ -n "$cost" ] && [ "$cost" != "0" ]; then
    cost_part=" ${c_dim}\$${cost}${c_reset}"
fi

# --- vim mode ---
vim_part=""
if [ -n "$vim_mode" ]; then
    if [ "$vim_mode" = "NORMAL" ]; then
        vim_part="${c_blue}N${c_reset} "
    else
        vim_part="${c_green}I${c_reset} "
    fi
fi

# --- assemble ---
out="${vim_part}"
out="${out}${c_cyan}${display_path}${c_reset}"
if [ -n "$branch" ]; then
    out="${out} ${c_magenta}${branch}${worktree}${c_reset}"
fi
out="${out} ${c_dim}[${c_reset}${c_orange}${model}${c_reset}${c_dim}]${c_reset}"
out="${out}${ctx_part}${cost_part}"

printf "%b" "$out"
