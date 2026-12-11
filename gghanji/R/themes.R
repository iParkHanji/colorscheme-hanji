# Background element: blank (transparent) by default, or an opaque fill.
hanji_surface <- function(fill, transparent) {
  if (isTRUE(transparent)) ggplot2::element_blank()
  else ggplot2::element_rect(fill = fill, color = NA)
}

#' Hanji Light Theme for ggplot2
#'
#' A clean, minimal theme with dark ink for light pages, using Hanji palette
#' colors. The chart background is transparent by default, so a saved chart
#' takes the colour of the page or box it is placed on.
#'
#' @param base_size Base font size (default: 11).
#' @param base_family Font family (default: system sans-serif).
#' @param transparent If `TRUE` (the default), leave the plot, panel and legend
#'   backgrounds empty; `ggplot2::ggsave()` then writes a transparent PNG. Use
#'   `FALSE` for a standalone image with the warm paper (light) or espresso
#'   (dark) background painted in.
#' @return A ggplot2 theme.
#' @export
#' @examples
#' library(ggplot2)
#' ggplot(iris, aes(Sepal.Length, Sepal.Width)) +
#'   geom_point() +
#'   theme_hanji_light()
theme_hanji_light <- function(base_size = 11, base_family = "", transparent = TRUE) {
  ggplot2::theme_minimal(base_size = base_size, base_family = base_family) +
    ggplot2::theme(
      plot.background    = hanji_surface("#F3EDDF", transparent),
      panel.background   = hanji_surface("#F3EDDF", transparent),
      panel.grid.major   = ggplot2::element_line(color = "#D6D2C6"),
      panel.grid.minor   = ggplot2::element_blank(),
      axis.text          = ggplot2::element_text(color = "#3A3A3E"),
      axis.title         = ggplot2::element_text(color = "#1C1C1E"),
      plot.title         = ggplot2::element_text(color = "#1C1C1E", face = "bold"),
      plot.subtitle      = ggplot2::element_text(color = "#5A5A64"),
      legend.background  = hanji_surface("#F3EDDF", transparent),
      legend.key         = hanji_surface("#F3EDDF", transparent),
      strip.background   = ggplot2::element_rect(fill = "#EAE2D2", color = NA),
      strip.text         = ggplot2::element_text(color = "#1C1C1E")
    )
}

#' Hanji Dark Theme for ggplot2
#'
#' A minimal theme with light ink for dark pages, using Hanji palette colors.
#' The chart background is transparent by default; see `theme_hanji_light()`.
#'
#' @inheritParams theme_hanji_light
#' @return A ggplot2 theme.
#' @export
#' @examples
#' library(ggplot2)
#' ggplot(iris, aes(Sepal.Length, Sepal.Width)) +
#'   geom_point() +
#'   theme_hanji_dark()
theme_hanji_dark <- function(base_size = 11, base_family = "", transparent = TRUE) {
  ggplot2::theme_minimal(base_size = base_size, base_family = base_family) +
    ggplot2::theme(
      plot.background    = hanji_surface("#1E1C1A", transparent),
      panel.background   = hanji_surface("#1E1C1A", transparent),
      panel.grid.major   = ggplot2::element_line(color = "#3E3A38"),
      panel.grid.minor   = ggplot2::element_blank(),
      axis.text          = ggplot2::element_text(color = "#B6B0AC"),
      axis.title         = ggplot2::element_text(color = "#DCD8D4"),
      plot.title         = ggplot2::element_text(color = "#DCD8D4", face = "bold"),
      plot.subtitle      = ggplot2::element_text(color = "#8A9199"),
      legend.background  = hanji_surface("#2E2C2A", transparent),
      legend.key         = hanji_surface("#2E2C2A", transparent),
      legend.text        = ggplot2::element_text(color = "#DCD8D4"),
      legend.title       = ggplot2::element_text(color = "#DCD8D4"),
      strip.background   = ggplot2::element_rect(fill = "#2E2C2A", color = NA),
      strip.text         = ggplot2::element_text(color = "#DCD8D4")
    )
}
