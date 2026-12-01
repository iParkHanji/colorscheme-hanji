;;; hanji-themes.el --- Warm paper-and-ink themes, built on Modus Themes -*- lexical-binding: t; -*-

;; Copyright (C) 2026 Kay Park
;; SPDX-License-Identifier: MIT
;; Author: Kay Park
;; URL: https://github.com/iParkHanji/emacs-hanji
;; Version: 2.0.0
;; Package-Requires: ((emacs "28.1") (modus-themes "5.2.0"))
;; Keywords: faces, theme

;;; Commentary:

;; Warm paper-and-ink colorscheme: ivory hanji paper (light), espresso ink (dark).
;; Built on Modus Themes for comprehensive face coverage.  It needs Modus
;; Themes 5.2 or later: bundled with Emacs 31, and available from GNU ELPA
;; (package `modus-themes') for Emacs 28 to 30.  Modus Themes is GPL-3.0-or-later
;; and is not included here.
;;
;; Use `hanji-themes-toggle' to switch between dark and light variants.
;; Heading sizes, mixed fonts and other styling follow the Modus Themes
;; options (`modus-themes-headings', `modus-themes-mixed-fonts', ...).

;;; Code:

(require 'modus-themes)

(defgroup hanji-themes nil
  "Hanji themes."
  :group 'faces
  :prefix "hanji-themes-")

(defcustom hanji-themes-to-toggle '(hanji-dark hanji-light)
  "Themes to toggle between."
  :type '(list symbol symbol)
  :group 'hanji-themes)

;;;###autoload
(defun hanji-themes-toggle ()
  "Toggle between hanji-dark and hanji-light."
  (interactive)
  (let* ((pair hanji-themes-to-toggle)
         (current (car custom-enabled-themes))
         (next (if (eq current (car pair)) (cadr pair) (car pair))))
    (mapc #'disable-theme custom-enabled-themes)
    (load-theme next :no-confirm)))

;; package.el puts this directory on `load-path' only; `load-theme'
;; searches `custom-theme-load-path'.
;;;###autoload
(when load-file-name
  (add-to-list 'custom-theme-load-path
               (file-name-as-directory (file-name-directory load-file-name))))

(provide 'hanji-themes)
;;; hanji-themes.el ends here
