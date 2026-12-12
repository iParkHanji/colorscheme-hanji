# Hanji Colorscheme Suite

A warm paper-and-ink colorscheme suite maintained by **Kay Park**.

- **Light:** warm paper (`#F3EDDF`) and dark ink.
- **Dark:** espresso (`#1E1C1A`) and warm light ink.
- Orange-led prose headings in Emacs, with separate syntax colors.
- A shared Python palette and generators for terminal, editor, UI, and chart styles.

## Development

```sh
cd hanji-palette
uv run pytest -q
uv run python -m hanji_palette.cli validate
uv run python -m hanji_palette.cli generate -o ..
```

Generation writes theme files into this checkout. It does not install them into
your home directory. Review generated changes before copying theme files to your
application configuration.

The palette CLI also supports `swatch` and `capture`; use `--help` for options.
This release ships no screenshots. New visual examples must be generated from
neutral sample content and reviewed before use.

## Tools

Each folder has its own README with install steps.

| Area | Folders |
| --- | --- |
| Terminals | [Ghostty](ghostty-hanji/README.md), [cmux](cmux-hanji/README.md), [kitty](kitty-hanji/README.md), [WezTerm](wezterm-hanji/README.md), [Terminal.app](terminal-hanji/README.md) |
| Shell and prompt | [fish](fish-hanji/README.md), [Starship](starship-hanji/README.md), [tmux](tmux-hanji/README.md), [herdr](herdr-hanji/README.md) |
| Command-line tools | [bat](bat-hanji/README.md), [delta](delta-hanji/README.md), [fzf](fzf-hanji/README.md), [lazygit](lazygit-hanji/README.md), [lsd](lsd-hanji/README.md), [yazi](yazi-hanji/README.md), [VHS](vhs-hanji/README.md) |
| Editors | [Emacs](https://github.com/iParkHanji/emacs-hanji) (own repository), [Engrave Faces](engrave-faces/README.org) (Emacs code export, GPL), [Neovim](nvim-hanji/README.md), [Xcode](xcode-hanji/README.md) |
| Coding agents | [Claude Code](claude-code-hanji/README.md), [Claude Code status line](cc-statusline-hanji/README.md), [Pi](pi-hanji/README.md), [T3 Code](t3code-hanji/README.md) |
| Apps and web | [Chrome](chrome-hanji/README.md), [CSS and Safari](css-hanji/README.md), [Raycast](raycast-hanji/README.md), [Slack](slack-hanji/README.md), [macOS colour lists](colorlist-hanji/README.md), [Blender](blender-hanji/README.md) |
| Charts and documents | [gghanji](gghanji/README.md) (R/ggplot2), [Matplotlib](mplstyle-hanji/README.md), [LaTeX colours](latex-hanji/README.md), [Microsoft Office](office-hanji/README.md) |
| Source | [hanji-palette](hanji-palette/README.md): the palette and the generators for all of the above |

Most theme files are generated from `hanji-palette`; each README says which files are generated and which are hand-written.

## Third-party code and licensing

`engrave-faces/` is third-party code, not a work authored solely by Kay Park.
Its Free Software Foundation copyright notices, TEC author attribution, and
GPL-3.0-or-later license are retained. The local version contains modifications.
See `engrave-faces/LICENCE` and source headers.

`nvim-hanji/` adapts its LSP semantic-token links from
[kanagawa.nvim](https://github.com/rebelot/kanagawa.nvim) (MIT, Copyright (c) 2021
Tommaso Laurenzi). Its notice is kept in `nvim-hanji/THIRD-PARTY-NOTICES.md`.

Original work by Kay Park is licensed under the [MIT License](LICENSE).
This root license does not replace licenses or copyright notices in third-party
components. In particular, Engrave Faces remains GPL-3.0-or-later.

Project: https://github.com/iParkHanji/colorscheme-hanji

See [CONTRIBUTING.md](CONTRIBUTING.md) for development, attribution, and safe
visual-example requirements.
