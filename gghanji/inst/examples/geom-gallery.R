#!/usr/bin/env Rscript
# gghanji geom gallery: about two dozen common ggplot2 layers, drawn with the
# Hanji themes and scales, one chart per PDF page.
#
# Data: datasets that ship with R and ggplot2 (mpg, diamonds, economics_long,
#   faithful, faithfuld, msleep, iris, mtcars, airquality, ToothGrowth,
#   LakeHuron), plus one labelled synthetic chart that shows all twelve colours.
#
# Usage: cd gghanji && Rscript inst/examples/geom-gallery.R
# Output: geom-gallery-light.pdf, geom-gallery-dark.pdf
#
# The PDFs paint the page colour in (transparent = FALSE), so each page shows
# the chart as it looks on warm paper or on espresso.

library(ggplot2)
pkgload::load_all(".", quiet = TRUE)

gallery <- function(theme) {
  dark <- theme == "dark"
  th <- if (dark) theme_hanji_dark(transparent = FALSE) else theme_hanji_light(transparent = FALSE)
  col <- function(name) hanji_color(name, theme = theme)
  colour_scale <- scale_colour_hanji(theme = theme)
  fill_scale <- scale_fill_hanji(theme = theme)
  page <- function(p, section, title) {
    p + th + labs(title = title, subtitle = section) +
      theme(plot.title.position = "plot")
  }

  list(
    # ── Distributions ──
    page(ggplot(diamonds, aes(price)) +
           geom_histogram(bins = 40, fill = col("blue")),
         "Distributions", "geom_histogram: diamond prices"),
    page(ggplot(iris, aes(Petal.Length, fill = Species)) +
           geom_density(alpha = 0.6, colour = NA) + fill_scale,
         "Distributions", "geom_density: petal length by species"),
    page(ggplot(mpg, aes(class, hwy, fill = class)) +
           geom_boxplot(show.legend = FALSE) + fill_scale,
         "Distributions", "geom_boxplot: highway mileage by car class"),
    page(ggplot(mpg, aes(drv, hwy, fill = drv)) +
           geom_violin(show.legend = FALSE) + fill_scale,
         "Distributions", "geom_violin: highway mileage by drive train"),
    page(ggplot(diamonds, aes(price, colour = cut)) +
           stat_ecdf(geom = "step") + colour_scale,
         "Distributions", "stat_ecdf: price by cut"),
    page(ggplot(faithful, aes(sample = eruptions)) +
           geom_qq(colour = col("purple")) + geom_qq_line(colour = col("orange")),
         "Distributions", "geom_qq: Old Faithful eruption times"),

    # ── Relationships ──
    page(ggplot(mpg, aes(displ, hwy, colour = class)) +
           geom_point(size = 2) + colour_scale,
         "Relationships", "geom_point: engine size and mileage"),
    page(ggplot(mpg, aes(cty, hwy)) +
           geom_jitter(width = 0.3, height = 0.3, colour = col("teal"), alpha = 0.7),
         "Relationships", "geom_jitter: city and highway mileage"),
    page(ggplot(mpg, aes(displ, hwy)) +
           geom_point(colour = col("blue"), alpha = 0.5) +
           geom_smooth(method = "loess", formula = y ~ x, colour = col("orange"),
                       fill = col("orange"), alpha = 0.2),
         "Relationships", "geom_smooth: a loess trend with its band"),
    page(ggplot(diamonds, aes(carat, price)) +
           geom_bin_2d(bins = 50) +
           scale_fill_gradient(low = col("blue"), high = col("orange")),
         "Relationships", "geom_bin_2d: carat and price"),
    page(ggplot(faithful, aes(eruptions, waiting)) +
           geom_point(colour = col("blue"), alpha = 0.5) +
           geom_rug(colour = col("red"), alpha = 0.5),
         "Relationships", "geom_rug: eruption length and waiting time"),
    page(ggplot(mtcars, aes(wt, mpg, label = rownames(mtcars))) +
           geom_point(colour = col("green")) +
           geom_text(size = 2.6, vjust = -0.8, check_overlap = TRUE,
                     colour = if (dark) "#DCD8D4" else "#1C1C1E"),
         "Relationships", "geom_text: labelled points"),

    # ── Comparisons ──
    page(ggplot(mpg, aes(class, fill = drv)) +
           geom_bar() + fill_scale,
         "Comparisons", "geom_bar: cars per class, stacked by drive train"),
    page(ggplot(mpg, aes(class, fill = drv)) +
           geom_bar(position = "dodge") + fill_scale,
         "Comparisons", "geom_bar, dodged"),
    page(ggplot(aggregate(len ~ supp + dose, ToothGrowth, mean),
                aes(factor(dose), len, fill = supp)) +
           geom_col(position = "dodge") + fill_scale +
           labs(x = "dose"),
         "Comparisons", "geom_col: mean tooth length"),
    page(ggplot(head(msleep[order(-msleep$sleep_total), ], 25),
                aes(sleep_total, reorder(name, sleep_total))) +
           geom_segment(aes(x = 0, xend = sleep_total, yend = reorder(name, sleep_total)),
                        colour = col("blue")) +
           geom_point(colour = col("orange")) +
           labs(y = NULL),
         "Comparisons", "geom_segment + geom_point: the 25 longest sleepers"),
    page(ggplot(transform(aggregate(hwy ~ class, mpg, mean),
                          type = ifelse(class == "suv", "highlight", "normal")),
                aes(reorder(class, hwy), hwy, fill = type)) +
           geom_col() + scale_fill_hanji_highlight(theme = theme) + labs(x = "class"),
         "Comparisons", "scale_fill_hanji_highlight: one bar picked out"),

    # ── Time and trends ──
    page(ggplot(subset(economics_long, variable %in% c("pce", "pop", "psavert", "uempmed")),
                aes(date, value01, colour = variable)) +
           geom_line() + colour_scale,
         "Time and trends", "geom_line: four economic series, rescaled"),
    page(ggplot(data.frame(year = as.numeric(time(LakeHuron)), level = as.numeric(LakeHuron)),
                aes(year, level)) +
           geom_area(fill = col("teal"), alpha = 0.4) + geom_line(colour = col("teal")) +
           coord_cartesian(ylim = c(575, 582)),
         "Time and trends", "geom_area: Lake Huron level"),
    page(ggplot(data.frame(year = as.numeric(time(LakeHuron)), level = as.numeric(LakeHuron)),
                aes(year, level)) +
           geom_ribbon(aes(ymin = level - 0.5, ymax = level + 0.5),
                       fill = col("blue"), alpha = 0.25) +
           geom_line(colour = col("blue")),
         "Time and trends", "geom_ribbon: a band around a series"),
    page(ggplot(airquality, aes(Day, Temp, colour = factor(Month))) +
           geom_step() + colour_scale + labs(colour = "Month"),
         "Time and trends", "geom_step: daily temperature by month"),

    # ── Uncertainty and reference ──
    page(ggplot(aggregate(hwy ~ class, mpg, function(v) c(m = mean(v), s = sd(v))) |>
                  (\(d) data.frame(class = d$class, m = d$hwy[, "m"], s = d$hwy[, "s"]))(),
                aes(class, m)) +
           geom_pointrange(aes(ymin = m - s, ymax = m + s), colour = col("purple")) +
           labs(y = "hwy (mean ± sd)"),
         "Uncertainty", "geom_pointrange: mean and spread"),
    page(ggplot(mtcars, aes(wt, mpg)) +
           geom_point(colour = col("blue")) +
           geom_hline(yintercept = mean(mtcars$mpg), colour = col("orange"), linetype = "dashed") +
           geom_vline(xintercept = mean(mtcars$wt), colour = col("orange"), linetype = "dashed") +
           annotate("text", x = 5, y = mean(mtcars$mpg) + 1.2, label = "mean mpg",
                    colour = col("orange"), size = 3),
         "Reference", "geom_hline, geom_vline and annotate"),

    # ── Surfaces ──
    page(ggplot(faithfuld, aes(waiting, eruptions, fill = density)) +
           geom_raster() +
           scale_fill_gradient(low = if (dark) "#1E1C1A" else "#F3EDDF", high = col("blue")),
         "Surfaces", "geom_raster: a density surface"),
    page(ggplot(faithfuld, aes(waiting, eruptions, z = density)) +
           geom_contour(colour = col("green")),
         "Surfaces", "geom_contour"),

    # ── Facets and the full palette ──
    page(ggplot(mpg, aes(displ, hwy)) +
           geom_point(colour = col("blue"), size = 1) + facet_wrap(~drv),
         "Facets", "facet_wrap: tinted strip labels"),
    page(ggplot(data.frame(x = rep(1:30, 12),
                           y = as.vector(outer(1:30, 1:12, function(x, k) sin(x / 5 + k / 2) + k)),
                           series = factor(rep(sprintf("%02d", 1:12), each = 30))),
                aes(x, y, colour = series)) +
           geom_line(linewidth = 1) + colour_scale,
         "Palette", "All twelve colours (synthetic data)")
  )
}

for (theme in c("light", "dark")) {
  out <- sprintf("geom-gallery-%s.pdf", theme)
  pdf(out, width = 8, height = 5.5)
  for (p in gallery(theme)) print(p)
  invisible(dev.off())
  cat("Wrote", out, "\n")
}
