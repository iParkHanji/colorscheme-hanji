from pathlib import Path
from ..runner import TapeBuilder, register_tape, vhs_theme_for

# Typed into the VHS shell; ~ keeps personal paths out of committed tapes.
SAMPLES_DIR = "~/workspace/colorscheme-hanji/hanji-palette/captures/samples"


@register_tape("wezterm")
def wezterm_tape(theme: str, output_dir: Path) -> str:
    tb = TapeBuilder()
    tb.set("Theme", vhs_theme_for(theme))
    tb.hide()
    tb.type(f"cd {SAMPLES_DIR} && clear")
    tb.enter()
    tb.sleep(1)
    tb.show()
    # --paging=never: otherwise bat opens $PAGER and the capture shows the pager
    # --line-range: the top of the sample (imports, constants, class) fits the frame
    tb.type("bat --theme='ansi' --paging=never --line-range=:32 showcase.py")
    tb.enter()
    tb.sleep(2)
    tb.screenshot(str(output_dir / f"{theme}.png"))
    return tb.build()
