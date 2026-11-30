backgrounds <- c("plot.background", "panel.background", "legend.background", "legend.key")

test_that("hanji themes leave the chart background transparent by default", {
  # A blank plot.background makes ggsave() write a transparent PNG, so the
  # chart takes the colour of whatever page or box it is placed on.
  for (th in list(theme_hanji_light(), theme_hanji_dark())) {
    for (name in backgrounds) {
      expect_s3_class(th[[name]], "element_blank")
    }
  }
})

test_that("transparent = FALSE keeps the opaque paper and espresso backgrounds", {
  light <- theme_hanji_light(transparent = FALSE)
  dark <- theme_hanji_dark(transparent = FALSE)
  for (name in backgrounds) {
    expect_identical(light[[name]]$fill, "#F3EDDF")
  }
  expect_identical(dark$plot.background$fill, "#1E1C1A")
  expect_identical(dark$legend.background$fill, "#2E2C2A")
})
