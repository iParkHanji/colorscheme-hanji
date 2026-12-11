"""The orange prose heading hierarchy stays independent of syntax colors."""
import pytest
from hanji_palette.palette import load_palette
from hanji_palette.generators.emacs import generate_emacs_theme
from hanji_palette.validate import contrast_ratio


@pytest.mark.parametrize("theme,colors", [
    ("light", ("#B74725", "#B74725", "#5C5852")),
    ("dark", ("#FEA413", "#D9B37A", "#B6B0AC")),
])
def test_emacs_prose_headings(theme, colors):
    palette = load_palette()
    output = generate_emacs_theme(palette, theme)
    for level, color in enumerate((colors[0], *colors, *([colors[2]] * 5))):
        assert f'(fg-heading-{level} "{color}")' in output
        assert contrast_ratio(color, palette[theme]["bg"]) >= 4.5
    assert '(constant yellow-warmer)' in output
    assert '(fnname cyan)' in output

