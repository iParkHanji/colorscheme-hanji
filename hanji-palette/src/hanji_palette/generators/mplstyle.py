"""Generate matplotlib style files from the hanji palette."""


def _q(hex_color: str) -> str:
    """Quote a hex color for mplstyle format."""
    return f'"{hex_color}"'


def generate_mplstyle(palette: dict, theme: str) -> str:
    """Generate a .mplstyle file for matplotlib."""
    t = palette[theme]
    bases = t["chart_bases"]
    midtones = t["chart_midtones"]
    # 12-color cycle: 6 bases then 6 midtones
    cycle = bases + midtones
    # mplstyle cycler format: cycler('color', ['#hex', '#hex', ...])
    cycle_items = ", ".join(f'"{c}"' for c in cycle)

    label = "Dark" if theme == "dark" else "Light"
    bg = _q(t["bg"])
    fg = _q(t["fg"])
    fg_dim = _q(t["fg_dim"])
    edge = _q(t["fg_muted"]) if theme == "dark" else _q(t["fg_subtle"])
    grid = _q(t["bg_hl"]) if theme == "dark" else _q(t["bg_alt"])
    legend_bg = _q(t["bg_alt"]) if theme == "dark" else bg
    legend_edge = _q(t["border"])

    return f"""\
# Hanji {label} — matplotlib style
# Install: cp to ~/.config/matplotlib/stylelib/hanji-{theme}.mplstyle
# Use: plt.style.use('hanji-{theme}')

axes.prop_cycle: cycler('color', [{cycle_items}])
axes.facecolor: {bg}
axes.edgecolor: {edge}
axes.labelcolor: {fg}
axes.grid: True

figure.facecolor: {bg}
figure.edgecolor: {bg}

text.color: {fg}

xtick.color: {fg_dim}
ytick.color: {fg_dim}

grid.color: {grid}
grid.alpha: 0.8
grid.linestyle: --

legend.facecolor: {legend_bg}
legend.edgecolor: {legend_edge}
legend.framealpha: 0.9
legend.labelcolor: {fg}

# Saved figures are transparent so they take the page colour; the colours
# below apply with plt.savefig(..., transparent=False).
savefig.transparent: True
savefig.facecolor: {bg}
savefig.edgecolor: {bg}
"""
