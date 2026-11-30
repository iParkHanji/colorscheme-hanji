#!/usr/bin/env Rscript
# Hanji Chart Showcase — New York air quality, May–September 1973
#
# Data: R's built-in `datasets::airquality` (daily ozone, solar radiation,
#   wind and temperature readings; 153 days). It ships with R, so nothing
#   needs downloading.
#
# Usage: cd gghanji && R --vanilla -e "source('inst/examples/showcase-airquality.R')"
# Output: docs/light.png, docs/dark.png

library(ggplot2)
pkgload::load_all(".")

aq <- datasets::airquality
vars <- c("Ozone", "Solar.R", "Wind", "Temp")
labels <- c(Ozone = "Ozone", Solar.R = "Solar", Wind = "Wind", Temp = "Temperature")

# Fill gaps with the column mean (Ozone and Solar.R have missing days)
for (v in vars) aq[[v]][is.na(aq[[v]])] <- mean(aq[[v]], na.rm = TRUE)
aq$day <- seq_len(nrow(aq))
aq$month <- factor(month.abb[aq$Month], levels = month.abb[5:9])
aq$kind <- ifelse(aq$Temp >= 80, "Hot day", "Mild day")

dir.create("docs", showWarnings = FALSE)

generate_showcase <- function(theme_name) {
  is_dark <- theme_name == "dark"
  theme_fn <- if (is_dark) theme_hanji_dark else theme_hanji_light
  spc <- hanji_spc(theme_name)
  bg <- if (is_dark) "#1E1C1A" else "white"
  pal <- hanji_pal(theme_name)

  plots <- list()

  # 1. Four daily series, standardised so they share one axis
  ts_df <- do.call(rbind, lapply(vars, function(v) data.frame(
    day = aq$day, value = as.numeric(scale(aq[[v]])), series = labels[[v]])))
  plots[[1]] <- ggplot(ts_df, aes(day, value, color = series)) +
    geom_line(linewidth = 0.5, alpha = 0.85) +
    scale_color_hanji(theme = theme_name) + theme_fn(base_size = 9) +
    labs(title = "Daily Readings (standardised)", x = "Day", y = "z-score", color = NULL)

  # 2. Temperature by month
  plots[[2]] <- ggplot(aq, aes(month, Temp, fill = month)) +
    geom_boxplot(show.legend = FALSE, outlier.size = 0.5) +
    scale_fill_hanji(theme = theme_name) + theme_fn(base_size = 9) +
    labs(title = "Temperature by Month", x = NULL, y = "°F")

  # 3. PCA of the four readings, hot vs mild days
  pca <- prcomp(aq[, vars], scale. = TRUE)
  pct <- round(summary(pca)$importance[2, 1:2] * 100, 1)
  pca_df <- data.frame(PC1 = pca$x[, 1], PC2 = pca$x[, 2], kind = aq$kind)
  plots[[3]] <- ggplot(pca_df, aes(PC1, PC2, color = kind)) +
    geom_point(size = 1.2, alpha = 0.6) +
    scale_color_manual(values = c("Mild day" = pal[[1]], "Hot day" = pal[[4]])) +
    theme_fn(base_size = 9) +
    labs(title = "PCA — Hot vs Mild Days", color = NULL,
         x = paste0("PC1 (", pct[1], "%)"), y = paste0("PC2 (", pct[2], "%)"))

  # 4. Mean ozone by month
  oz <- aggregate(Ozone ~ month, data = aq, FUN = mean)
  plots[[4]] <- ggplot(oz, aes(month, Ozone, fill = month)) +
    geom_col(show.legend = FALSE) +
    scale_fill_hanji(theme = theme_name) + theme_fn(base_size = 9) +
    labs(title = "Mean Ozone by Month", x = NULL, y = "ppb")

  # 5. Control chart of daily temperature (first 100 days)
  temp <- aq$Temp[1:100]
  cl <- mean(temp); sigma <- sd(temp)
  ucl <- cl + 3 * sigma; lcl <- cl - 3 * sigma
  cc_df <- data.frame(x = 1:100, value = temp)
  viol <- cc_df[cc_df$value > ucl | cc_df$value < lcl, ]
  plots[[5]] <- ggplot(cc_df, aes(x, value)) +
    geom_line(color = spc["data_points"], linewidth = 0.5) +
    geom_point(color = spc["data_points"], size = 1) +
    geom_hline(yintercept = cl, color = spc["center_line"], linewidth = 1) +
    geom_hline(yintercept = c(ucl, lcl), color = spc["control_limit"], linetype = "dashed") +
    {if (nrow(viol) > 0) geom_point(data = viol, color = spc["violation"], size = 2.5, shape = 18)} +
    theme_fn(base_size = 9) +
    labs(title = "Control Chart — Temperature", x = "Day", y = "°F")

  # 6. Ozone on hot vs mild days
  plots[[6]] <- ggplot(aq, aes(Ozone, fill = kind)) +
    geom_histogram(bins = 25, alpha = 0.6, position = "identity") +
    scale_fill_manual(values = c("Mild day" = pal[[1]], "Hot day" = pal[[4]])) +
    theme_fn(base_size = 9) +
    labs(title = "Ozone — Hot vs Mild Days", x = "ppb", y = "Days", fill = NULL)

  combined <- gridExtra::arrangeGrob(
    grobs = plots, ncol = 3,
    top = grid::textGrob(
      paste0("Hanji ", tools::toTitleCase(theme_name), " — New York Air Quality, May–September 1973\n",
             "Data: R datasets::airquality"),
      gp = grid::gpar(fontsize = 13, fontface = "bold",
                      col = if (is_dark) "#DCD8D4" else "#1C1C1E")
    )
  )

  png(paste0("docs/", theme_name, ".png"), width = 1600, height = 1100, res = 150, bg = bg)
  grid::grid.draw(combined)
  dev.off()
  cat("  Generated docs/", theme_name, ".png\n", sep = "")
}

generate_showcase("light")
generate_showcase("dark")
cat("Done!\n")
