;;; hanji-light-theme.el --- Hanji light theme, built on Modus Themes -*- lexical-binding: t; -*-

;; Copyright (C) 2026 Kay Park
;; SPDX-License-Identifier: MIT
;; Author: Kay Park
;; URL: https://github.com/iParkHanji/emacs-hanji

;;; Commentary:

;; Light variant of the Hanji colorscheme.
;; Built on Modus Themes (5.2 or later) for 200+ face coverage.
;; Requires `hanji-themes' for shared infrastructure.

;;; Code:

(require 'hanji-themes)

;;; Layer 1: Core palette (named colors)

(defvar hanji-themes-light-palette
  (modus-themes-generate-palette
   '(;; Backgrounds
     (bg-main  "#F3EDDF")
     (bg-dim   "#EAE2D2")
     (bg-active "#D6D2C6")
     (bg-inactive "#E5E1D6")
     (border  "#D6D2C6")

     ;; Foregrounds
     (fg-main  "#1B1916")
     (fg-dim   "#3A3733")
     (fg-alt   "#5C5852")

     ;; Core hues — WCAG-refined
     (blue          "#23438E")
     (blue-warmer   "#2E55B0")
     (blue-cooler   "#1B3470")
     (blue-faint    "#2E55B0")
     (blue-intense  "#1B3470")

     (red           "#C4181F")
     (red-warmer    "#D4252C")
     (red-cooler    "#9E1319")
     (red-faint     "#D4252C")
     (red-intense   "#9E1319")

     (green         "#247B2B")
     (green-warmer  "#43AD49")
     (green-cooler  "#246C29")
     (green-faint   "#43AD49")
     (green-intense "#246C29")

     (yellow        "#816915")
     (yellow-warmer "#956003")
     (yellow-cooler "#7C6519")
     (yellow-faint  "#FEA413")
     (yellow-intense "#C9A63E")

     (magenta       "#7A4FA0")
     (magenta-warmer "#9B6ABF")
     (magenta-cooler "#613E80")
     (magenta-faint "#9B6ABF")
     (magenta-intense "#613E80")

     (cyan          "#27757D")
     (cyan-warmer   "#3A9BA5")
     (cyan-cooler   "#236068")
     (cyan-faint    "#3A9BA5")
     (cyan-intense  "#236068")

     ;; Extended named colors
     (rust  "#7A4E02")
     (gold  "#7C6519")
     (olive "#6E6A63")

     ;; Special
     (bg-completion "#D6E3F3")
     (bg-hover      "#D6D2C6")
     (bg-hover-secondary "#E5E1D6")
     (bg-hl-line    "#EAE2D2")

     ;; Diff backgrounds
     (bg-added                 "#E8F5E8")
     (bg-added-faint           "#F0FAF0")
     (bg-added-refine          "#C8E8C8")
     (bg-removed               "#F5E8E8")
     (bg-removed-faint         "#FAF0F0")
     (bg-removed-refine        "#E8C8C8")
     (bg-changed               "#F5F0E0")
     (bg-changed-faint         "#FAF8F0")
     (bg-changed-refine        "#E8E0C0")

     ;; Subtle backgrounds for regions, prompts
     (bg-red-subtle            "#F5E0E0")
     (bg-green-subtle          "#E0F0E0")
     (bg-yellow-subtle         "#F0ECD0")
     (bg-blue-subtle           "#E0E4F0")
     (bg-magenta-subtle        "#EDE0F0")
     (bg-cyan-subtle           "#E0F0F0")

     ;; Nuanced backgrounds (lighter tint)
     (bg-red-nuanced           "#FAF0F0")
     (bg-green-nuanced         "#F0FAF0")
     (bg-yellow-nuanced        "#FAF8F0")
     (bg-blue-nuanced          "#F0F2FA")
     (bg-magenta-nuanced       "#F5F0FA")
     (bg-cyan-nuanced          "#F0FAFA")

     ;; Intense backgrounds
     (bg-red-intense     "#9E1319")
     (bg-green-intense   "#246C29")
     (bg-yellow-intense  "#7A4E02")
     (bg-blue-intense    "#1B3470")
     (bg-magenta-intense "#613E80")
     (bg-cyan-intense    "#236068")

     ;; Graphs
     (bg-graph-blue-0          "#2FAFEF")
     (bg-graph-blue-1          "#79B8FF")
     (bg-graph-green-0         "#2CC22C")
     (bg-graph-green-1         "#60E060")
     (bg-graph-magenta-0       "#BF94FE")
     (bg-graph-magenta-1       "#E0B0FF")
     (bg-graph-red-0           "#EF7969")
     (bg-graph-red-1           "#FFAAB4")
     (bg-graph-yellow-0        "#F0D000")
     (bg-graph-yellow-1        "#F5E870"))
   'warm)
  "Core palette for `hanji-light'.")

;;; Layer 2: User palette (empty, for user overrides)

(defvar hanji-themes-light-palette-user nil
  "User overrides for `hanji-light' palette.")

;;; Layer 3: Semantic overrides (mappings)

(defvar hanji-themes-light-palette-overrides
  `(;; Syntax
    (keyword blue)
    (builtin blue-warmer)
    (fnname cyan)
    (string green)
    (type magenta)
    (constant yellow-warmer)
    (variable fg-main)
    (comment fg-alt)
    (docstring green-faint)
    (docmarkup green-faint)

    ;; Operators and delimiters
    (bracket fg-alt)
    (delimiter fg-alt)
    (operator fg-alt)
    (number yellow-warmer)
    (punctuation fg-alt)

    ;; Orange-led prose hierarchy (Org and Markdown); syntax unchanged.
    (fg-heading-0 "#B74725")
    (fg-heading-1 "#B74725")
    (fg-heading-2 "#B74725")
    (fg-heading-3 "#5C5852")
    (fg-heading-4 "#5C5852")
    (fg-heading-5 "#5C5852")
    (fg-heading-6 "#5C5852")
    (fg-heading-7 "#5C5852")
    (fg-heading-8 "#5C5852")

    ;; Status
    (err red)
    (warning yellow-warmer)
    (info blue)

    ;; Diff/VC
    (fg-added green)
    (fg-added-intense green-cooler)
    (fg-changed yellow-warmer)
    (fg-changed-intense yellow-intense)
    (fg-removed red)
    (fg-removed-intense red-cooler)

    ;; Line numbers
    (fg-line-number-inactive fg-alt)
    (fg-line-number-active fg-dim)
    (bg-line-number-inactive bg-main)
    (bg-line-number-active bg-dim)

    ;; Prompts
    (fg-prompt blue)

    ;; Completion
    (fg-completion-match-0 blue)
    (fg-completion-match-1 magenta)
    (fg-completion-match-2 cyan)
    (fg-completion-match-3 green)

    ;; Paren match
    (fg-paren-match blue)
    (bg-paren-match "#D6D2C6")

    ;; Links
    (underline-link blue)
    (underline-link-visited magenta)

    ;; Region
    (bg-region "#D6E3F3")

    ;; Prose
    (prose-todo red)
    (prose-done green))
  "Semantic palette overrides for `hanji-light'.")

;;; Theme declaration

(modus-themes-theme 'hanji-light
  'hanji
  "Hanji light theme — warm ivory background with the Hanji dyes."
  'light
  'hanji-themes-light-palette
  'hanji-themes-light-palette-user
  'hanji-themes-light-palette-overrides)

(provide-theme 'hanji-light)
(provide 'hanji-light-theme)
;;; hanji-light-theme.el ends here
