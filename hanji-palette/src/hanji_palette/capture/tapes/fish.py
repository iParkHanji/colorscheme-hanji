from pathlib import Path
from ..runner import (TapeBuilder, register_tape, vhs_theme_for,
                      COLORSCHEME, DEMO_DIR, SAMPLES_DIR)


@register_tape("fish")
def fish_tape(theme: str, output_dir: Path) -> str:
    tb = TapeBuilder()
    tb.set("Theme", vhs_theme_for(theme))
    tb.setup(theme, DEMO_DIR)
    tb.hide()
    tb.type("fish --no-config")
    tb.enter()
    tb.sleep(1)
    tb.type(f"source {COLORSCHEME}/fish-hanji/hanji-{theme}.fish")
    tb.enter()
    tb.sleep(0.5)
    tb.type('function fish_prompt; echo -n (basename $PWD)"> "; end; clear')
    tb.enter()
    tb.show()
    # set -S with explicit names only: a bare set -S would print exported secrets
    tb.type("echo 'Hello from fish shell' && ls && set -S fish_color_command fish_color_error")
    tb.enter()
    tb.sleep(2)
    tb.screenshot(str(output_dir / f"{theme}.png"))
    tb.type("exit")
    tb.enter()
    return tb.build()
