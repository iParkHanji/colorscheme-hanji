# Hanji for Postext

Hand-written A4 **Hanji Paper Light** design manifests for [Postext](https://postext.dev/) (`>= 1.149`), using the canonical `hanji-colors.sty` light and `OnSurface` tokens (`#F3EDDF` paper, `#EAE2D2` code surface, `#E5E1D6` keycap card, `#D6D2C6` rule, `#1B1916` ink, `#5C5852` subtle/comments, `#23438E` cobalt, `#236068` cyan, `#246C29` green, `#7A4E02` orange, `#C4181F` red). Verified with `postext check --json` at **0 WCAG AA contrast issues** and **0 missing PDF glyphs**.

## Previews

| Korean (`hanji-a4-ko.json`) | English (`hanji-a4-en.json`) |
| --- | --- |
| ![Korean A4 Hanji Paper Light preview rendered with Postext](images/preview-ko.png) | ![English A4 Hanji Paper Light preview rendered with Postext](images/preview-en.png) |

*Generated directly by `postext image --page 1 --dpi 150` from neutral sample Markdown (a Sieve of Eratosthenes listing and palette table).*

## Files

- `hanji-a4-ko.json` — Korean / mixed Korean–English A4 reports (`locale: "ko"`, `wordBreak: "keep-all"`, KS X 1026-1 line breaking, `maxJustifyTracking: 30`, `Noto Serif KR` body, `Noto Sans KR` headings & running header/footer so PDF embeds every Hangul glyph cleanly, `JetBrains Mono` code + `key` chip style).
- `hanji-a4-en.json` — English A4 reports (`locale: "en"`, top-level `symbolFont: "Noto Serif KR"` so inline Korean terms embed cleanly in PDFs, `Noto Serif` body, `Noto Sans` headings & running header/footer, `JetBrains Mono` code + `key` chip style).

## Usage

```bash
# Preflight layout & WCAG AA contrast check (agent-readable JSON)
npx --yes postext-cli check report.md --config hanji-a4-ko.json --json

# Render print-grade PDF, HTML, or EPUB 3 from the same Markdown source
npx --yes postext-cli pdf report.md --config hanji-a4-ko.json -o report.pdf
npx --yes postext-cli build report.md --config hanji-a4-ko.json --pdf report.pdf --epub report.epub --html report.html
```

Requires no local TeX install; Postext caches the referenced Google Fonts (`Noto Serif KR`, `Noto Sans KR`, `Noto Serif`, `Noto Sans`, `JetBrains Mono`) on first run.
