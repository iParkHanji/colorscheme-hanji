test_that("hanji_pal returns 12 colors by default", {
  pal <- hanji_pal()
  expect_length(pal, 12)
})

test_that("hanji_color returns correct hex colors for the light theme", {
  expected <- c(
    blue = "#23438E",
    orange = "#C25609",
    green = "#017939",
    red = "#C4181F",
    teal = "#2D7A82",
    purple = "#873D8E"
  )

  actual <- vapply(names(expected), hanji_color, character(1))
  expect_identical(unname(actual), unname(expected))
})

test_that("hanji_color returns correct hex colors for the dark theme", {
  expected <- c(
    blue = "#5C8CFF",
    orange = "#FEA413",
    green = "#3DDC84",
    red = "#FF5C5C",
    teal = "#3A9BA5",
    purple = "#A274C3"
  )

  actual <- vapply(
    names(expected),
    function(name) hanji_color(name, theme = "dark"),
    character(1)
  )
  expect_identical(unname(actual), unname(expected))
})

test_that("hanji_color errors on invalid color names", {
  expect_error(hanji_color("invalid"), "`name` must be one of:")
})

test_that("hanji_pal returns valid hex colors", {
  pal <- hanji_pal()
  expect_true(all(grepl("^#[0-9A-Fa-f]{6}$", pal)))
})

test_that("hanji_pal returns a named vector with expected names", {
  pal <- hanji_pal()
  expected_names <- c(
    "blue", "orange", "green", "red", "teal", "purple",
    "blue2", "orange2", "green2", "red2", "teal2", "purple2"
  )

  expect_named(pal, expected_names)
  expect_identical(names(pal), expected_names)
})

test_that("hanji_pal n parameter works", {
  expect_length(hanji_pal(n = 6), 6)
  expect_length(hanji_pal(n = 3), 3)
})

test_that("hanji_pal dark theme works", {
  pal <- hanji_pal("dark")
  expect_length(pal, 12)
  expect_true(all(grepl("^#[0-9A-Fa-f]{6}$", pal)))
})

test_that("hanji_spc returns named vector", {
  spc <- hanji_spc()
  expect_length(spc, 5)
  expect_named(spc, c("center_line", "data_points", "control_limit",
                       "spec_limit", "violation"))
})

test_that("hanji_spc rejects an unknown theme like hanji_pal does", {
  expect_error(hanji_spc("blue"), "`theme` must be either")
  expect_identical(hanji_spc("dark")[["violation"]], "#FF5C5C")
})

test_that("theme_hanji_light returns a ggplot2 theme", {
  th <- theme_hanji_light()
  expect_s3_class(th, "theme")
})

test_that("theme_hanji_dark returns a ggplot2 theme", {
  th <- theme_hanji_dark()
  expect_s3_class(th, "theme")
})

test_that("hanji_pal gives twelve different colours in both themes", {
  # Levels 3 and 9 once shared the same green.
  for (theme in c("light", "dark")) {
    expect_false(anyDuplicated(toupper(hanji_pal(theme))) > 0, info = theme)
  }
})

test_that("gghanji's palettes match the hanji-palette chart series", {
  # Keep in step with hanji-palette/src/hanji_palette/palette_data.py
  expect_identical(unname(hanji_pal("light"))[9], "#517D5B")
})
