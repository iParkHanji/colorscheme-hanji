from pathlib import Path
from ..runner import (TapeBuilder, register_tape, vhs_theme_for,
                      COLORSCHEME, DEMO_DIR, SAMPLES_DIR)


@register_tape("fzf")
def fzf_tape(theme: str, output_dir: Path) -> str:
    tb = TapeBuilder(output=str(output_dir / f"{theme}.gif"))
    tb.set("Theme", vhs_theme_for(theme))
    tb.setup(theme, DEMO_DIR)
    tb.hide()
    tb.type(f"source {COLORSCHEME}/fzf-hanji/hanji-{theme}.sh && clear")
    tb.enter()
    tb.sleep(0.5)
    tb.show()
    tb.type("find . -name '*.py' | fzf --preview 'bat --color=always {}'")
    tb.enter()
    tb.sleep(2)
    tb.type("palette")
    tb.sleep(1)
    tb.screenshot(str(output_dir / f"{theme}.png"))
    tb.ctrl("c")
    return tb.build()
