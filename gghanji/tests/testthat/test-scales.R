test_that("scale_color_hanji returns a ggplot2 scale", {
  s <- scale_color_hanji()
  expect_s3_class(s, "Scale")
})

test_that("scale_fill_hanji_highlight returns a ggplot2 scale", {
  s <- scale_fill_hanji_highlight()
  expect_s3_class(s, "Scale")
})

test_that("scale_fill_hanji works with n colors", {
  s <- scale_fill_hanji()
  expect_identical(s$palette(4), unname(hanji_pal(n = 4)))
})

test_that("hanji scales colour every level (no NA from palette names)", {
  d <- data.frame(x = 1:4, y = 1:4, g = c("a", "b", "c", "d"))
  col <- ggplot2::ggplot_build(ggplot2::ggplot(d, ggplot2::aes(x, y, colour = g)) +
    ggplot2::geom_point() + scale_color_hanji())$data[[1]]$colour
  fil <- ggplot2::ggplot_build(ggplot2::ggplot(d, ggplot2::aes(g, y, fill = g)) +
    ggplot2::geom_col() + scale_fill_hanji())$data[[1]]$fill
  expect_false(anyNA(col))
  expect_false(anyNA(fil))
})
