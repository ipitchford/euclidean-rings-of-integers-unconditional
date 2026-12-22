# Environment

- Note: built with `latexmk -norc -pdf -interaction=nonstopmode -halt-on-error weinberger.tex`
  (pdfTeX 1.40.29, TeX Live via TinyTeX; amsart, Latin Modern fonts); 6 pages.
- Illustration: `verify/check.py`, Python standard library only (tested with CPython 3.14.7 on macOS 27.3,
  Apple M2, one thread). Any Python >= 3.8 should reproduce `verify/expected/` exactly; outputs are
  integer counts and fixed-precision ratios.
- Research CI: ubuntu-24.04 with CPython 3.14.7, `bash verify/verify.sh quick`.
- External formal dependency (not rebuilt here): Lean v4.34.1, Mathlib `d13f23b7`, release commit
  `d4095ece07abc1a29b3b774a14932f72dc158b13` (see README.md).
