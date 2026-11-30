# When the tests run from a source checkout, load the package code from R/.
# Under R CMD check the installed package is already attached, so do nothing.
r_dir <- Filter(dir.exists, c("R", file.path("..", "..", "R")))[1]
if (!is.na(r_dir)) {
  for (path in list.files(r_dir, pattern = "\\.[Rr]$", full.names = TRUE)) {
    source(path, local = globalenv())
  }
}
