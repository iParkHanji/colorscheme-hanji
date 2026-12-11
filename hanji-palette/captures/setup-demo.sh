#!/bin/sh
# Recreates the neutral demo project used by the VHS capture tapes (fzf, lsd,
# yazi, fish, and lazygit/starship via its fake git history). Nothing here
# contains real project names, accounts or commit authors.
# Run by capture-env.sh; HANJI_DEMO_DIR overrides the location (tests).
set -e
D="${HANJI_DEMO_DIR:-$HOME/hanji-demo/project}"
SRC="$(cd "$(dirname "$0")/.." && pwd)/src/hanji_palette"
rm -rf "$D"
mkdir -p "$D"/src/palette "$D"/src/utils "$D"/tests "$D"/docs "$D"/scripts "$D"/assets "$D"/config
cp "$SRC/palette.py" "$SRC/palette_data.py" "$D/src/palette/"
printf '"""Demo package."""\n' > "$D/src/palette/__init__.py"
printf 'def hex_to_rgb(value: str) -> tuple:\n    value = value.lstrip("#")\n    return tuple(int(value[i:i+2], 16) for i in (0, 2, 4))\n' > "$D/src/utils/colors.py"
printf 'def test_load():\n    assert True\n' > "$D/tests/test_palette.py"
printf 'def test_theme():\n    assert True\n' > "$D/tests/test_theme.py"
printf '# Demo project\n\nA small palette library used for terminal screenshots.\n' > "$D/README.md"
printf '[project]\nname = "demo"\nversion = "0.1.0"\n' > "$D/pyproject.toml"
printf 'MIT License\n' > "$D/LICENSE"; printf 'test:\n\tpytest -q\n' > "$D/Makefile"
printf '# Index\n' > "$D/docs/index.md"; printf '#!/bin/sh\necho build\n' > "$D/scripts/build.sh"; chmod +x "$D/scripts/build.sh"
printf '<svg xmlns="http://www.w3.org/2000/svg"/>\n' > "$D/assets/logo.svg"; printf 'theme = "hanji"\n' > "$D/config/settings.toml"
# A git history for lazygit/starship: neutral author, fixed dates, no hooks or
# signing (the user's global git config must not leak into the screenshots).
g() {  # g DATE git-args...
  _d=$1; shift
  GIT_AUTHOR_NAME=demo GIT_AUTHOR_EMAIL=demo@example.invalid \
  GIT_COMMITTER_NAME=demo GIT_COMMITTER_EMAIL=demo@example.invalid \
  GIT_AUTHOR_DATE="$_d" GIT_COMMITTER_DATE="$_d" \
  git -C "$D" -c commit.gpgsign=false -c core.hooksPath=/dev/null "$@"
}
git -C "$D" -c init.defaultBranch=main init -q
g 2026-01-05T10:00:00 add README.md LICENSE pyproject.toml
g 2026-01-05T10:00:00 commit -q -m "Initial project layout"
g 2026-01-06T14:30:00 add src tests
g 2026-01-06T14:30:00 commit -q -m "Add palette module and tests"
g 2026-01-08T09:15:00 add .
g 2026-01-08T09:15:00 commit -q -m "Add docs, scripts and assets"
# one pending change, so lazygit's files panel and starship's git status show something
printf '\nRun `make test` to check the palette.\n' >> "$D/README.md"
echo "demo ready: $D"
