#!/usr/bin/env bash
# TPM plugin entry point for tmux-hanji

CURRENT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

theme=$(tmux show-option -gqv "@hanji-theme")
theme="${theme:-dark}"

tmux source-file "$CURRENT_DIR/hanji-${theme}.tmux.conf"
