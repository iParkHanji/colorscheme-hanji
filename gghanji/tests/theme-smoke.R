# Dependency-light regression test: Rscript gghanji/tests/theme-smoke.R
source("gghanji/R/themes.R")
# Keep the default graphics device from leaving Rplots.pdf in the checkout.
grDevices::pdf(file = NULL)
light <- theme_hanji_light()
opaque <- theme_hanji_light(transparent = FALSE)
for (name in c("plot.background", "panel.background", "legend.background", "legend.key")) {
  stopifnot(inherits(light[[name]], "element_blank"))
  stopifnot(identical(opaque[[name]]$fill, "#F3EDDF"))
}
stopifnot(identical(light$strip.background$fill, "#EAE2D2"))
stopifnot(identical(theme_hanji_dark(transparent = FALSE)$plot.background$fill, "#1E1C1A"))
for (theme in list(light, theme_hanji_dark())) {
  plot <- ggplot2::ggplot(iris, ggplot2::aes(Sepal.Length, Sepal.Width)) +
    ggplot2::geom_point() + theme
  stopifnot(inherits(ggplot2::ggplotGrob(plot), "gtable"))
}
invisible(grDevices::dev.off())
cat("PASS: chart surfaces and light/dark ggplot rendering\n")
