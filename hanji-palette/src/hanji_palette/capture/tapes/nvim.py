from pathlib import Path
from ..runner import (TapeBuilder, register_tape, vhs_theme_for,
                      COLORSCHEME, DEMO_DIR, SAMPLES_DIR)


@register_tape("nvim")
def nvim_tape(theme: str, output_dir: Path) -> str:
    tb = TapeBuilder(output=str(output_dir / f"{theme}.gif"))
    tb.set("Theme", vhs_theme_for(theme))
    tb.setup(theme, SAMPLES_DIR)
    # --clean -i NONE: no user config, plugins or saved cursor positions
    # hanji.load() takes the variant from setup({theme=...}), default dark
    tb.type(f"nvim --clean -i NONE --cmd 'set rtp^={COLORSCHEME}/nvim-hanji' "
            f"-c 'set termguicolors number' "
            f"-c \"lua require('hanji').setup({{theme='{theme}'}})\" "
            f"-c 'syntax on' -c 'colorscheme hanji' showcase.py")
    tb.enter()
    tb.sleep(3)
    tb.screenshot(str(output_dir / f"{theme}.png"))
    tb.sleep(1)
    tb.type("gg")
    tb.sleep(0.5)
    tb.type("G")
    tb.sleep(0.5)
    tb.type(":q!")
    tb.enter()
    return tb.build()
