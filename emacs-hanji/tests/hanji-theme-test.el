;;; hanji-theme-test.el --- Batch regression checks -*- lexical-binding: t; no-byte-compile: t; -*-

;; Copyright (C) 2026 Kay Park
;; SPDX-License-Identifier: MIT

(require 'ert)
(require 'org)
(require 'markdown-mode)
(require 'hanji-themes)

(ert-deftest hanji-prose-palettes ()
  (dolist (spec '((hanji-light "#F3EDDF" "#B74725" "#B74725" "#5C5852")
                  (hanji-dark "#1E1C1A" "#FEA413" "#D9B37A" "#B6B0AC")))
    (mapc #'disable-theme custom-enabled-themes)
    (load-theme (car spec) t)
    ;; Batch frames lack truecolor; inspect the generated theme face specs.
    (let ((settings (get (car spec) 'theme-settings)))
      (dolist (pair `((default ,(nth 1 spec) :background)
                      (modus-themes-heading-0 ,(nth 2 spec) :foreground)
                      (modus-themes-heading-1 ,(nth 2 spec) :foreground)
                      (modus-themes-heading-2 ,(nth 3 spec) :foreground)
                      (modus-themes-heading-3 ,(nth 4 spec) :foreground)))
        (let* ((entry (seq-find (lambda (s) (and (eq (car s) 'theme-face)
                                                (eq (cadr s) (car pair)))) settings))
               (attrs (cdar (nth 3 entry))))
          (should (equal (plist-get attrs (nth 2 pair)) (cadr pair)))))
      (dolist (pair '((org-document-title . modus-themes-heading-0)
                      (org-level-1 . modus-themes-heading-1)
                      (org-level-2 . modus-themes-heading-2)
                      (markdown-header-face-1 . modus-themes-heading-1)
                      (markdown-header-face-2 . modus-themes-heading-2)))
        (let* ((entry (seq-find (lambda (s) (and (eq (car s) 'theme-face)
                                                (eq (cadr s) (car pair)))) settings))
               (attrs (cdar (nth 3 entry))))
          (should (eq (plist-get attrs :inherit) (cdr pair))))))))

(ert-deftest hanji-themes-installed-package-finds-its-themes ()
  "After package.el activates the package, `load-theme' finds both themes.
package.el puts the package directory on `load-path' only, so the
package's autoloads must add it to `custom-theme-load-path'."
  (require 'package)
  (let ((src (file-name-directory (locate-library "hanji-themes")))
        (dir (file-name-as-directory (make-temp-file "hanji-themes-" t)))
        (custom-theme-load-path (list 'custom-theme-directory t))
        (load-path load-path))
    (unwind-protect
        (progn
          (dolist (file '("hanji-themes.el" "hanji-dark-theme.el" "hanji-light-theme.el"))
            (copy-file (expand-file-name file src) dir))
          (package-generate-autoloads "hanji-themes" dir)
          (load (expand-file-name "hanji-themes-autoloads.el" dir) nil t)
          (dolist (theme '("hanji-dark" "hanji-light"))
            (let ((found (locate-file (concat theme "-theme.el") (custom-theme--load-path))))
              (should found)
              (should (file-equal-p (file-name-directory found) dir)))))
      (delete-directory dir t))))

(ert-run-tests-batch-and-exit)
