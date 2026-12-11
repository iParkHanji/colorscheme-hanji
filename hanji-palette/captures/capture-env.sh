# Isolated, theme-specific shell environment for VHS captures.
#
# Sourced (hidden) at the start of each capture tape:
#   source ~/workspace/colorscheme-hanji/hanji-palette/captures/capture-env.sh dark|light
#
# Everything is built from the theme folders of this checkout into a throwaway cache folder, so a
# capture shows the theme being documented, not whatever the user's own
# bat/lsd/yazi configs happen to load, and never pages or prints accounts.

_hanji_theme="${1:?usage: source capture-env.sh dark|light}"
_hanji_cs="$HOME/workspace/colorscheme-hanji"
_hanji_root="${XDG_CACHE_HOME:-$HOME/.cache}/hanji-capture/$_hanji_theme"
rm -rf "$_hanji_root"
mkdir -p "$_hanji_root/bat-src/themes" "$_hanji_root/lsd" \
         "$_hanji_root/yazi/flavors/hanji-$_hanji_theme.yazi" "$_hanji_root/gcloud"

# bat, and delta (which reads bat's theme cache): themes from bat-hanji only
cp "$_hanji_cs"/bat-hanji/hanji-*.tmTheme "$_hanji_root/bat-src/themes/"
bat cache --build --source "$_hanji_root/bat-src" --target "$_hanji_root/bat" >/dev/null 2>&1
: > "$_hanji_root/bat-config"
export BAT_CACHE_PATH="$_hanji_root/bat"
export BAT_CONFIG_PATH="$_hanji_root/bat-config"
export BAT_THEME="hanji-$_hanji_theme"

# lsd on macOS reads ~/.config/lsd and ignores XDG_CONFIG_HOME, so point it at
# this cache's config with --config-file, and at the theme by file path.
# No user/group blocks, so the owner never appears in a screenshot.
cp "$_hanji_cs/lsd-hanji/hanji-$_hanji_theme.yaml" "$_hanji_root/lsd/colors.yaml"
printf 'color:\n  theme: %s\nicons:\n  when: always\nblocks: [permission, size, date, name]\n' \
  "$_hanji_root/lsd/colors.yaml" > "$_hanji_root/lsd/config.yaml"
export HANJI_LSD_CONFIG="$_hanji_root/lsd/config.yaml"
# A path theme also prints a 'themes directory is deprecated' warning; drop it.
# (Output is piped, hence icons: when: always above.)
lsd() { command lsd --config-file "$HANJI_LSD_CONFIG" "$@" 2>&1 | grep -v "directory is deprecated"; }

# delta ignores BAT_CACHE_PATH; it reads bat themes from $XDG_CACHE_HOME/bat
_hanji_delta_cache="$_hanji_root"
delta() { XDG_CACHE_HOME="$_hanji_delta_cache" command delta "$@"; }

# Neutral demo project for fzf/lsd/yazi/fish (no real names or accounts)
sh "$_hanji_cs/hanji-palette/captures/setup-demo.sh" >/dev/null

# yazi: the yazi-hanji flavor, used for both appearances
cp "$_hanji_cs/yazi-hanji/hanji-$_hanji_theme.toml" \
   "$_hanji_root/yazi/flavors/hanji-$_hanji_theme.yazi/flavor.toml"
printf '[flavor]\ndark = "hanji-%s"\nlight = "hanji-%s"\n' \
  "$_hanji_theme" "$_hanji_theme" > "$_hanji_root/yazi/theme.toml"
export YAZI_CONFIG_HOME="$_hanji_root/yazi"

# No pagers (bat/delta would open $PAGER), true color for emacs -nw,
# and an empty gcloud config so prompts can't show the signed-in account.
export PAGER=cat BAT_PAGER=cat DELTA_PAGER=cat COLORTERM=truecolor
export CLOUDSDK_CONFIG="$_hanji_root/gcloud"

unset _hanji_theme _hanji_cs _hanji_root
