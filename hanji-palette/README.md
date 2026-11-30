# hanji-palette

The single source of the Hanji colours, and the generators that turn them into theme files for every tool in this suite. It also checks contrast, draws a palette swatch, and records terminal demos with VHS.

## Layout

- `src/hanji_palette/palette_data.py`: the palette. Light (warm paper `#F3EDDF`, dark ink) and dark (espresso `#1E1C1A`, warm light ink) ramps, the shared `dye` colours, terminal ANSI colours, chart series and the SPC chart colours.
- `src/hanji_palette/generators/`: one module per tool. `generators/__init__.py` maps each output file (for example `kitty-hanji/hanji-dark.conf`) to the function that writes it.
- `src/hanji_palette/validate.py`, `harmony.py`: WCAG contrast checks and hue, saturation and lightness statistics.
- `src/hanji_palette/swatch.py`: the palette swatch image.
- `src/hanji_palette/capture/`, `captures/`: VHS tape builders, the isolated shell setup for recordings, a neutral demo project and sample files.
- `tests/`: the test suite.

## Requirements

Python 3.11 or later and [uv](https://docs.astral.sh/uv/). The only runtime dependency is Matplotlib (for the swatch).

## Commands

Run these from `hanji-palette/`:

    uv run pytest -q                                    # tests
    uv run python -m hanji_palette.cli validate         # contrast and harmony report
    uv run python -m hanji_palette.cli generate -o ..   # rewrite the theme files in this checkout
    uv run python -m hanji_palette.cli swatch -o swatch.png

From the repository root, `bash manage.sh generate` runs `validate` and then `generate`, and `bash manage.sh test` runs the tests.

`validate` checks the semantic text colours against the page background in both themes and exits with an error if any pair is below 4.5:1. `generate` writes files only inside the checkout; it never installs anything into your home folder, commits or pushes. Review the diff after generating.

## Changing a colour

1. Edit `palette_data.py` (or the generator, if the change is specific to one tool).
2. Run `bash manage.sh generate` from the repository root.
3. Run the tests and look at the diff of the generated files.
4. Two outputs keep their own copy of colours and are not generated: `gghanji/R/palettes.R` and the presets in `engrave-faces/engrave-faces.el`. Edit them by hand; the tests fail until they match the palette again.

## Adding a tool

1. Add `generators/<tool>.py` with a function that takes the palette (and the theme name, if it writes one file per theme) and returns the file text.
2. Register the output paths in `generators/__init__.py`.
3. Add tests in `tests/test_generators.py`. Where the tool is installable, test that it accepts the file, as the tests for lsd and tmux do.
4. Add a `README.md` in the tool's folder. READMEs are written by hand; no command overwrites them.

## Recording demos (`capture`)

    uv run python -m hanji_palette.cli capture bat --dry-run
    uv run python -m hanji_palette.cli capture --phase vhs

`capture` writes VHS tape files to `<tool>-hanji/docs/` and, without `--dry-run`, runs [VHS](https://github.com/charmbracelet/vhs) to record a PNG or GIF for each theme. Only the terminal tools (phase `vhs`) are implemented; browser and GUI tools are skipped. The recorded shell sources `captures/capture-env.sh`, which builds each tool's config from this checkout in a throwaway cache folder, so a recording shows the theme and not your own setup. The tapes expect the checkout at `~/workspace/colorscheme-hanji` (a symlink is fine) and a demo project made by `captures/setup-demo.sh` at `~/hanji-demo/project`.

This release ships no screenshots. Read the rules for visual examples in [CONTRIBUTING.md](../CONTRIBUTING.md) before recording any.

## License

MIT. See [LICENSE](../LICENSE).
