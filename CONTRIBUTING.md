# Contributing to Hanji

Hanji is maintained by Kay Park:
https://github.com/iParkHanji/colorscheme-hanji

## Development and verification

The shared palette lives in `hanji-palette/src/hanji_palette/palette_data.py`.
Change generator inputs rather than only editing generated outputs.

```sh
cd hanji-palette
uv run pytest -q
uv run python -m hanji_palette.cli validate
uv run python -m hanji_palette.cli generate -o ..
```

Review generated diffs and test the affected application. Python tests alone do
not establish that every application renders a theme correctly. Do not run
installation, commit, push, or history-rewrite operations as part of generation.

Some Python tests also load files into the real tool when it is installed
(lsd, tmux, Neovim, and the Claude Code status line script with jq), and skip
otherwise. The Neovim check can be run on its own:

```sh
XDG_STATE_HOME="$(mktemp -d)" nvim --headless --clean -l nvim-hanji/tests/compile-cache.lua
```

Each tool folder has a hand-written `README.md` (Engrave Faces keeps its upstream
`README.org`). No command generates or overwrites them; update the README when a
change affects install steps or file names.

From the repository root, the dependency-light R theme check is:

```sh
Rscript gghanji/tests/theme-smoke.R
```

It requires ggplot2. The fuller R suite additionally needs testthat:

```sh
R CMD INSTALL gghanji && Rscript -e 'testthat::test_dir("gghanji/tests/testthat")'
```

The Emacs themes live in their own repository,
[emacs-hanji](https://github.com/iParkHanji/emacs-hanji). `generate` writes its
two theme files into a checkout of it next to this one (`../emacs-hanji`), and
skips them with a notice when there is none; the hanji-palette tests that read
that checkout skip as well. Commit the regenerated files in emacs-hanji and run
its checks there (see its CONTRIBUTING.md).

## Visual examples

Use an isolated demo environment containing neutral prose, standalone algorithms,
or clearly labeled synthetic charts. Do not include SQL, database schemas, API
routes, payloads or structures, even if they are toy or synthetic examples.
Do not capture real work buffers, logs, credentials, personal paths, hostnames,
or unrelated desktop windows. Inspect the complete image, metadata, and every
frame of animations before submitting them. A clean secret scan is not a visual
review. New media must not reuse unreviewed legacy captures.

The capture tooling (`hanji-palette capture`) types paths into a recorded shell
and expects a checkout at `~/workspace/colorscheme-hanji` (a symlink is fine)
and a neutral demo repository at `~/hanji-demo/project`. The current release
ships no screenshots.

## Licenses and attribution

Original work by Kay Park is MIT-licensed. Preserve the copyright and license
notice when distributing copies or substantial portions. A repository link is
welcome; personal notification and credit on every screenshot are not required
by MIT. Contributions must be yours to contribute under the applicable license.

Third-party components retain their licenses and attribution. Engrave Faces is
GPL-3.0-or-later; do not apply the root MIT license to those files or remove
upstream author/copyright notices. Mark modifications as required by their
licenses. Report unclear provenance before proposing a license change.

## AI assistance

AI coding tools assisted portions of development and release preparation.
Verification results must identify tests actually run and checks not performed.
Do not claim an independent model review that did not happen.

Automatic AI co-author or AI-assistance commit trailers are not used. Preserve
real human authorship and third-party attribution. If a contribution has an
external disclosure requirement, discuss it rather than silently suppressing it.
Do not include private agent memory, transcripts, global user configuration, or
internal workflow instructions in contributions.
