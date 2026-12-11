from pathlib import Path
from ..runner import TapeBuilder, register_tape, vhs_theme_for, DEMO_DIR

THEME_DIR = "~/workspace/colorscheme-hanji/starship-hanji"


@register_tape("starship")
def starship_tape(theme: str, output_dir: Path) -> str:
    tb = TapeBuilder(height=300)
    tb.set("Theme", vhs_theme_for(theme))
    tb.setup(theme, DEMO_DIR)  # neutral demo repo for the git segment
    tb.hide()
    # Empty gcloud config: the gcloud segment would print the signed-in account
    tb.type("export CLOUDSDK_CONFIG=$(mktemp -d)")
    tb.enter()
    # VHS starts a plain bash, so load starship with the theme file being shown
    tb.type(f'export STARSHIP_CONFIG={THEME_DIR}/hanji-{theme}.toml '
            f'&& eval "$(starship init bash)" && clear')
    tb.enter()
    tb.sleep(1)
    tb.show()
    tb.enter()
    tb.sleep(1)
    tb.type("git status")
    tb.enter()
    tb.sleep(1)
    tb.screenshot(str(output_dir / f"{theme}.png"))
    return tb.build()
