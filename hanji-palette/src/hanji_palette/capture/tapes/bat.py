from pathlib import Path
from ..runner import (TapeBuilder, register_tape, vhs_theme_for,
                      COLORSCHEME, DEMO_DIR, SAMPLES_DIR)


@register_tape("bat")
def bat_tape(theme: str, output_dir: Path) -> str:
    tb = TapeBuilder()
    tb.set("Theme", vhs_theme_for(theme))
    tb.setup(theme, SAMPLES_DIR)  # BAT_THEME=hanji-<theme> from the repo theme
    tb.type("bat --paging=never --line-range=:32 showcase.py")
    tb.enter()
    tb.sleep(2)
    tb.screenshot(str(output_dir / f"{theme}.png"))
    return tb.build()
