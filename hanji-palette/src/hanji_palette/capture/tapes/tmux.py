from pathlib import Path
from ..runner import (TapeBuilder, register_tape, vhs_theme_for,
                      COLORSCHEME, DEMO_DIR, SAMPLES_DIR)


@register_tape("tmux")
def tmux_tape(theme: str, output_dir: Path) -> str:
    tb = TapeBuilder()
    tb.set("Theme", vhs_theme_for(theme))
    tb.setup(theme, SAMPLES_DIR)
    tb.hide()
    # Separate server without the user's tmux.conf: only the theme file applies
    # RGB override as in a typical tmux.conf, so 24-bit colors aren't reduced
    tb.type(f"tmux -L hanji-capture -f /dev/null start-server "
            f"\\; set -g default-terminal tmux-256color "
            f"\\; set -as terminal-overrides ',xterm-256color:RGB' "
            f"\\; source-file {COLORSCHEME}/tmux-hanji/hanji-{theme}.tmux.conf "
            f"\\; new-session -d -s capture \"env PS1='> ' bash --norc --noprofile\"")
    tb.enter()
    tb.sleep(1)
    tb.type("tmux -L hanji-capture send-keys -t capture "
            "'bat --paging=never --line-range=:30 showcase.py' Enter")
    tb.enter()
    tb.sleep(1)
    tb.type("tmux -L hanji-capture attach -t capture")
    tb.enter()
    tb.sleep(2)
    tb.show()
    tb.screenshot(str(output_dir / f"{theme}.png"))
    tb.hide()
    tb.ctrl("b")
    tb.type("d")
    tb.sleep(0.5)
    tb.type("tmux -L hanji-capture kill-server")
    tb.enter()
    return tb.build()
