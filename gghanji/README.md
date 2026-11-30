# gghanji

Hanji colour scales and themes for [ggplot2](https://ggplot2.tidyverse.org). The light theme puts dark ink on a light page; the dark theme puts light ink on a dark page. Chart backgrounds are transparent by default, so a saved chart takes the colour of the page, slide or box it is placed on.

## Install

From a clone of this repository, in a shell at the repository root:

    R CMD INSTALL gghanji

Or from GitHub with the `remotes` package:

    remotes::install_github("iParkHanji/colorscheme-hanji", subdir = "gghanji")

gghanji needs ggplot2 3.0.0 or later.

## Use

    library(ggplot2)
    library(gghanji)

    p <- ggplot(iris, aes(Sepal.Length, Sepal.Width, colour = Species)) +
      geom_point() +
      scale_colour_hanji() +
      theme_hanji_light()
    ggsave("iris.png", p)

For a dark page, use the dark scale and the dark theme together:

    ggplot(iris, aes(Sepal.Length, Sepal.Width, colour = Species)) +
      geom_point() +
      scale_colour_hanji(theme = "dark") +
      theme_hanji_dark()

## Functions

| Function | What it gives |
| --- | --- |
| `theme_hanji_light(base_size = 11, base_family = "", transparent = TRUE)` | ggplot2 theme: dark ink, warm grid lines, tinted facet strips. |
| `theme_hanji_dark(...)` | The same for dark pages: light ink on espresso. |
| `scale_colour_hanji(theme = "light", ...)`, `scale_color_hanji(...)` | Discrete colour scale with up to 12 colours. |
| `scale_fill_hanji(theme = "light", ...)` | Discrete fill scale with up to 12 colours. |
| `scale_fill_hanji_highlight(highlight_color = "red", normal_color = "blue", theme = "light", ...)` | Fill scale for data with the two levels `highlight` and `normal`. |
| `hanji_pal(theme = "light", n = 12)` | The palette as a named character vector of hex colours. |
| `hanji_color(name, theme = "light")` | One base colour: `"blue"`, `"orange"`, `"green"`, `"red"`, `"teal"` or `"purple"`. |
| `hanji_spc(theme = "light")` | Colours for statistical process control charts: `center_line`, `data_points`, `control_limit`, `spec_limit` and `violation`. |

`theme` is always `"light"` or `"dark"`; anything else is an error. Extra arguments (`...`) go to the underlying ggplot2 scale.

## The palette

Each theme has twelve colours: six base colours (blue, orange, green, red, teal, purple), then six companions (`blue2` ... `purple2`). The scales use them in that order.

- **Light:** the base colours have at least 4.5:1 contrast on white and 3.9:1 on the warm paper page; the companions at least 3.9:1 on white and 3.3:1 on paper. All are above the 3:1 that chart marks need.
- **Dark:** the base colours have at least 4.7:1 contrast on the espresso page, the companions at least 4.9:1.
- All twelve colours in a theme are different.

With more than twelve levels the scale runs out of colours; group small levels or use facets.

## Transparent and painted backgrounds

`transparent = TRUE` (the default) leaves the plot, panel and legend backgrounds empty, and `ggsave()` then writes a PNG with a transparent background. Use the light theme on light and print pages and the dark theme on dark pages.

For a standalone image with the paper (`#F3EDDF`) or espresso (`#1E1C1A`) background painted in:

    theme_hanji_light(transparent = FALSE)
    theme_hanji_dark(transparent = FALSE)

## Examples

`inst/examples/` holds longer example scripts with built-in or clearly labelled synthetic data. Run them from the `gghanji` folder; they load the package from source with `pkgload`.

- `geom-gallery.R`: about two dozen common ggplot2 layers (distributions, relationships, comparisons, time series, uncertainty, surfaces, facets), one chart per page, written to `geom-gallery-light.pdf` and `geom-gallery-dark.pdf`. Needs only ggplot2.
- `chart-showcase.R`: six charts in both themes: multi-series lines, grouped scatter, box plot, histogram overlay, an SPC control chart and a bar chart.
- `showcase-airquality.R`: New York air quality data from R's `datasets` package. Needs `gridExtra`.
- `showcase-readme.R`: six charts, light and dark side by side. Needs `gridExtra`.

For example:

    Rscript inst/examples/geom-gallery.R

## Tests

From the repository root:

    Rscript gghanji/tests/theme-smoke.R
    R CMD INSTALL gghanji && Rscript -e 'testthat::test_dir("gghanji/tests/testthat")'

Checked with R 4.6 and ggplot2: the testthat suite and the smoke test pass, and `R CMD check` reports Status OK (with the optional suggested packages not installed).

## Related

- `mplstyle-hanji/`: the same palette and transparent backgrounds for Matplotlib.
- `hanji-palette/`: where the colours are defined (`palette_data.py`, `chart_bases` and `chart_midtones`). This package keeps its own copy in `R/palettes.R`; a `hanji-palette` test fails if the two drift apart.

## License

MIT. See [LICENSE.md](LICENSE.md). (`LICENSE` holds the short form that R packages use.)
