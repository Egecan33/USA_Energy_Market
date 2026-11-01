# Vendored Assets

`kb dashboard build` inlines these files into `dashboard/dist/index.html`, so the page needs no
network. Each folder keeps the licence of its package. Nothing else is vendored.

| Package | Version | Licence | Taken from | Files kept |
|---|---|---|---|---|
| `fflate` | 0.8.2 | MIT | <https://registry.npmjs.org/fflate/-/fflate-0.8.2.tgz> | `umd/index.js` as `fflate-0.8.2.min.js`, `LICENSE` |
| `katex` | 0.19.0 | MIT | <https://registry.npmjs.org/katex/-/katex-0.19.0.tgz> | `dist/katex.min.js`, `dist/katex.min.css`, the 20 `dist/fonts/*.woff2` |
| `@fontsource/barlow` | 5.3.0 | OFL-1.1 | <https://registry.npmjs.org/@fontsource/barlow/-/barlow-5.3.0.tgz> | `files/`, latin and latin-ext, 400, 500 and 600 normal |
| `@fontsource/barlow-semi-condensed` | 5.3.0 | OFL-1.1 | <https://registry.npmjs.org/@fontsource/barlow-semi-condensed/-/barlow-semi-condensed-5.3.0.tgz> | `files/`, latin and latin-ext, 400, 500 and 600 normal |
| `@fontsource/source-serif-4` | 5.3.1 | OFL-1.1 | <https://registry.npmjs.org/@fontsource/source-serif-4/-/source-serif-4-5.3.1.tgz> | `files/`, latin and latin-ext, 400 normal, 400 italic and 600 normal |

KaTeX 0.19.1 was nine days old when this was vendored on 2026-11-01, so 0.19.0 was taken instead.

## Turkish Letters

Both subsets are needed. `ı` sits in `latin`, while `ş`, `ğ` and `İ` sit in `latin-ext`. On
2026-11-01 every vendored face was read with fontTools, and each covers ş Ş ğ Ğ ı İ ç Ç ö Ö ü Ü
across its two subsets. `src/kb/dashboard.py` gives each subset the `unicode-range` from the
package's own stylesheet, so a browser picks the right file letter by letter.

KaTeX's stylesheet offers WOFF2, WOFF and TTF. The build keeps the WOFF2 source and removes the
other two, which is why only WOFF2 is here.

## Updating

Pack the release into an empty folder and copy the same files across:

```bash
npm pack katex@<version> --ignore-scripts
tar -xzf katex-<version>.tgz
```

Then update the table above and run `uv run pytest tests/test_dashboard.py`, which checks that
every face has both subsets, that each folder has its licence and that the stylesheet inlines
completely.
