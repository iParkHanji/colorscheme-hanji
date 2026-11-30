from pathlib import Path
from ..runner import (TapeBuilder, register_tape, vhs_theme_for,
                      COLORSCHEME, DEMO_DIR, SAMPLES_DIR)


@register_tape("lazygit")
def lazygit_tape(theme: str, output_dir: Path) -> str:
    tb = TapeBuilder(output=str(output_dir / f"{theme}.gif"))
    tb.set("Theme", vhs_theme_for(theme))
    tb.setup(theme, DEMO_DIR)  # neutral demo repo: names and log are fake
    tb.hide()
    tb.type(f"LG_CONFIG_FILE={COLORSCHEME}/lazygit-hanji/hanji-{theme}.yml lazygit")
    tb.enter()
    tb.sleep(2)
    tb.show()
    tb.screenshot(str(output_dir / f"{theme}.png"))
    tb.sleep(1)
    tb.type("2")
    tb.sleep(1)
    tb.type("q")
    return tb.build()
