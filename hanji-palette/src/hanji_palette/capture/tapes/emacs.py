from pathlib import Path
from ..runner import (TapeBuilder, register_tape, vhs_theme_for,
                      COLORSCHEME, DEMO_DIR, SAMPLES_DIR)


@register_tape("emacs")
def emacs_tape(theme: str, output_dir: Path) -> str:
    tb = TapeBuilder(output=str(output_dir / f"{theme}.gif"))
    tb.set("Theme", vhs_theme_for(theme))
    tb.setup(theme, SAMPLES_DIR)  # COLORTERM=truecolor for emacs -nw
    # -Q: built-in modus-themes sits in etc/themes (not on load-path), and
    # load-theme searches custom-theme-load-path, so add both directories.
    tb.type(
        f"emacs -nw -Q -L {COLORSCHEME}/emacs-hanji "
        f"--eval '(add-to-list (quote load-path) (expand-file-name \"themes\" data-directory))' "
        f"--eval '(add-to-list (quote custom-theme-load-path) "
        f"(expand-file-name \"{COLORSCHEME}/emacs-hanji\"))' "
        f"--eval '(load-theme (quote hanji-{theme}) t)' showcase.py"
    )
    tb.enter()
    tb.sleep(4)
    tb.screenshot(str(output_dir / f"{theme}.png"))
    tb.sleep(1)
    tb.ctrl("x")
    tb.ctrl("c")
    return tb.build()
