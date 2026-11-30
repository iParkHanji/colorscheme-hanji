#' Hanji Discrete Color Scale
#'
#' @param theme Character. "light" (default) or "dark".
#' @param ... Additional arguments passed to
#'   \code{\link[ggplot2]{discrete_scale}}.
#' @return A ggplot2 scale.
#' @export
#' @examples
#' library(ggplot2)
#' ggplot(iris, aes(Sepal.Length, Sepal.Width, color = Species)) +
#'   geom_point() +
#'   scale_color_hanji()
scale_color_hanji <- function(theme = "light", ...) {
  pal <- hanji_pal(theme)
  ggplot2::discrete_scale(
    "colour",
    # unname(): ggplot2 >= 3.5 matches a named palette to the data by name
    palette = function(n) unname(pal[seq_len(n)]),
    ...
  )
}

#' @rdname scale_color_hanji
#' @export
scale_colour_hanji <- scale_color_hanji

#' Hanji Discrete Fill Scale
#'
#' @inheritParams scale_color_hanji
#' @return A ggplot2 scale.
#' @export
#' @examples
#' library(ggplot2)
#' ggplot(mpg, aes(class, fill = class)) +
#'   geom_bar() +
#'   scale_fill_hanji()
scale_fill_hanji <- function(theme = "light", ...) {
  pal <- hanji_pal(theme)
  ggplot2::discrete_scale(
    "fill",
    # unname(): ggplot2 >= 3.5 matches a named palette to the data by name
    palette = function(n) unname(pal[seq_len(n)]),
    ...
  )
}

#' Hanji Highlight Fill Scale
#'
#' Convenience fill scale for binary highlight vs normal categories.
#'
#' @param highlight_color Character. Highlight color name from the Hanji base
#'   palette.
#' @param normal_color Character. Normal color name from the Hanji base palette.
#' @param theme Character. "light" (default) or "dark".
#' @param ... Additional arguments passed to
#'   \code{\link[ggplot2]{scale_fill_manual}}.
#' @return A ggplot2 scale.
#' @export
#' @examples
#' library(ggplot2)
#' df <- data.frame(x = c("A", "B"), y = c(1, 2), type = c("normal", "highlight"))
#' ggplot(df, aes(x, y, fill = type)) +
#'   geom_col() +
#'   scale_fill_hanji_highlight()
scale_fill_hanji_highlight <- function(highlight_color = "red",
                                       normal_color = "blue",
                                       theme = "light",
                                       ...) {
  ggplot2::scale_fill_manual(
    values = c(
      highlight = hanji_color(highlight_color, theme = theme),
      normal = hanji_color(normal_color, theme = theme)
    ),
    ...
  )
}
