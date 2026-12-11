#!/bin/sh
# Hanji Light — fzf color configuration
# Source this file or copy the export line to your shell rc

export FZF_DEFAULT_OPTS="$FZF_DEFAULT_OPTS \
  --color=fg:#1B1916,bg:#F3EDDF,hl:#247B2B \
  --color=fg+:#1B1916,bg+:#D6D2C6,hl+:#43AD49 \
  --color=prompt:#23438E,pointer:#23438E,marker:#956003 \
  --color=spinner:#7A4FA0,info:#7D7871,header:#3A3733 \
  --color=border:#D6D2C6,label:#3A3733,separator:#D6D2C6 \
  --color=gutter:#F3EDDF"
