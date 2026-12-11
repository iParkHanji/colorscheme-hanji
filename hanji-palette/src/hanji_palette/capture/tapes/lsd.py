from pathlib import Path
from ..runner import (TapeBuilder, register_tape, vhs_theme_for,
                      COLORSCHEME, DEMO_DIR, SAMPLES_DIR)


@register_tape("lsd")
def lsd_tape(theme: str, output_dir: Path) -> str:
    tb = TapeBuilder()
    tb.set("Theme", vhs_theme_for(theme))
    tb.setup(theme, DEMO_DIR)  # lsd() uses the repo theme, no owner columns
    tb.type("lsd -l --color=always")
    tb.enter()
    tb.sleep(2)
    tb.screenshot(str(output_dir / f"{theme}.png"))
    return tb.build()
