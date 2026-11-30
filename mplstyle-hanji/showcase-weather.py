#!/usr/bin/env python3
"""Hanji Chart Showcase — synthetic weather stations.

Generates PNG screenshots for README documentation.

Data: synthetic daily temperatures for six weather stations over one year,
generated with a fixed seed (no download, no real measurements).

Usage: python showcase-weather.py
Output: docs/light.png, docs/dark.png
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

# -- Synthetic data: six stations, 365 days --
rng = np.random.default_rng(1973)
stations = [f"Station {c}" for c in "ABCDEF"]
days = np.arange(365)
season = np.sin(2 * np.pi * (days - 105) / 365)               # warm mid-year
offsets = np.array([0.0, 1.5, -2.0, 3.0, -1.0, 0.5])           # local climate
spread = np.array([8.0, 7.0, 9.5, 6.0, 8.5, 7.5])              # seasonal swing
temps = 14 + offsets + np.outer(season, spread) + rng.normal(0, 2.2, (365, 6))
rainy = rng.random(365) < 0.3                                  # rainy days
temps[rainy] -= 2.5                                            # rain cools the day

SPC_LIGHT = {
    "center_line": "#23438E", "data_points": "#5A7EB0",
    "control_limit": "#6A6A6A", "spec_limit": "#C25609", "violation": "#C4181F",
}
SPC_DARK = {
    "center_line": "#5C8CFF", "data_points": "#6B8AD8",
    "control_limit": "#8A9199", "spec_limit": "#FEA413", "violation": "#FF5C5C",
}


def generate(theme: str):
    try:
        plt.style.use(f"hanji-{theme}.mplstyle")
    except OSError:
        plt.style.use(f"hanji-{theme}")

    colors = plt.rcParams["axes.prop_cycle"].by_key()["color"]
    spc = SPC_LIGHT if theme == "light" else SPC_DARK

    fig = plt.figure(figsize=(16, 12))
    fig.suptitle(f"Hanji {theme.title()} — Six Weather Stations",
                 fontsize=16, fontweight="bold", y=0.98)
    fig.text(0.5, 0.955, "Data: synthetic, generated with a fixed seed",
             ha="center", fontsize=9, style="italic",
             color="#7A7A84" if theme == "light" else "#8A9199")
    gs = GridSpec(2, 3, figure=fig, hspace=0.32, wspace=0.3, top=0.92, bottom=0.06)

    # 1. Daily temperature, first 120 days, standardised
    ax1 = fig.add_subplot(gs[0, 0])
    n = 120
    for i, name in enumerate(stations):
        col = temps[:n, i]
        ax1.plot((col - col.mean()) / col.std(), linewidth=0.9, color=colors[i],
                 label=name, alpha=0.85)
    ax1.set_title("Daily Temperature (standardised)")
    ax1.set_xlabel("Day")
    ax1.set_ylabel("z-score")
    ax1.legend(fontsize=7, ncol=2)

    # 2. Box plot per station
    ax2 = fig.add_subplot(gs[0, 1])
    bp = ax2.boxplot([temps[:, i] for i in range(6)], tick_labels=stations, patch_artist=True)
    for patch, c in zip(bp["boxes"], colors[:6]):
        patch.set_facecolor(c)
        patch.set_alpha(0.7)
    ax2.set_title("Temperature by Station")
    ax2.set_ylabel("°C")
    ax2.tick_params(axis="x", rotation=30)

    # 3. PCA of the six stations, rainy vs dry days
    ax3 = fig.add_subplot(gs[0, 2])
    centered = temps - temps.mean(axis=0)
    U, S, _ = np.linalg.svd(centered, full_matrices=False)
    pcs = U[:, :2] * S[:2]
    ratio = S[:2] ** 2 / (S ** 2).sum()
    ax3.scatter(pcs[~rainy, 0], pcs[~rainy, 1], c=colors[0], s=12, alpha=0.5, label="Dry")
    ax3.scatter(pcs[rainy, 0], pcs[rainy, 1], c=colors[3], s=20, alpha=0.7, label="Rainy", marker="x")
    ax3.set_title("PCA — Rainy vs Dry Days")
    ax3.set_xlabel(f"PC1 ({ratio[0]:.1%})")
    ax3.set_ylabel(f"PC2 ({ratio[1]:.1%})")
    ax3.legend(fontsize=8)

    # 4. Seasonal swing per station
    ax4 = fig.add_subplot(gs[1, 0])
    ax4.bar(stations, temps.std(axis=0), color=colors[:6])
    ax4.set_title("Temperature Spread by Station")
    ax4.set_ylabel("Std dev (°C)")
    ax4.tick_params(axis="x", rotation=30)

    # 5. Control chart, Station A, first 100 days
    ax5 = fig.add_subplot(gs[1, 1])
    series = temps[:100, 0]
    cl, sigma = series.mean(), series.std()
    ucl, lcl = cl + 3 * sigma, cl - 3 * sigma
    ax5.plot(series, color=spc["data_points"], linewidth=0.8, marker="o", markersize=2)
    ax5.axhline(cl, color=spc["center_line"], linewidth=1.5, label="CL")
    ax5.axhline(ucl, color=spc["control_limit"], linestyle="--", linewidth=0.8, label="UCL/LCL")
    ax5.axhline(lcl, color=spc["control_limit"], linestyle="--", linewidth=0.8)
    out = np.where((series > ucl) | (series < lcl))[0]
    if len(out):
        ax5.scatter(out, series[out], color=spc["violation"], s=50, marker="D", zorder=5,
                    label="Outside limits")
    ax5.set_title("Control Chart — Station A")
    ax5.set_xlabel("Day")
    ax5.legend(fontsize=7)

    # 6. Station A on rainy vs dry days
    ax6 = fig.add_subplot(gs[1, 2])
    ax6.hist(temps[~rainy, 0], bins=30, alpha=0.6, color=colors[0], label="Dry")
    ax6.hist(temps[rainy, 0], bins=30, alpha=0.6, color=colors[3], label="Rainy")
    ax6.set_title("Station A — Rainy vs Dry Days")
    ax6.set_xlabel("°C")
    ax6.set_ylabel("Days")
    ax6.legend(fontsize=8)

    plt.savefig(f"docs/{theme}.png", dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  Generated docs/{theme}.png")


if __name__ == "__main__":
    import os
    os.makedirs("docs", exist_ok=True)
    generate("light")
    generate("dark")
    print("Done!")
