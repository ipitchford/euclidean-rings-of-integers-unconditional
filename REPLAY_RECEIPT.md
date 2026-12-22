# Release replay

The frozen candidate package (16 files plus its `SHA256SUMS`) was replayed once, from a fresh extraction of a ZIP of
those files, before the release was assembled. The released files differ from the replayed bytes only as follows: the DOI
and version were added to the date line of `paper/weinberger.tex`, and `paper/weinberger.pdf` was rebuilt from that
source with `latexmk -norc -pdf -halt-on-error` (6 pages; every label keeps its number and page); the DOI and links to
the release records were added to `README.md` and `AI_INDEX.md`; `SHA256SUMS` was regenerated and now lists every file
except itself. Added: this receipt, `RESEARCH_GATES.json`, `CITATION.cff`, `.zenodo.json` and
`.github/workflows/verify.yml` (records CC0-1.0; workflow MIT). No code and no expected output changed.

- Replayed ZIP: SHA-256 `6fded93f716729a1eb8be739a568f323a34f9202ebabba41a560209ed74429d4`.
- Started 2026-12-22T19:04:44Z; ended 2026-12-22T19:04:46Z (UTC).
- Machine: Apple M2 8 cores, 16 GB; one thread.
- Interpreter: CPython 3.14.7 (`PYTHON=/opt/homebrew/bin/python3.14 bash verify/verify.sh full`).

## Results

1. `SHA256SUMS` matched all 16 listed files before the run.
2. `bash verify/verify.sh full` exited 0 and ended with `PASS. All full checks reproduced their expected output.`
   It ran `verify/check.py` with `python -I -B -O` for X = 200000 and X = 2000000 and compared each output exactly
   with `verify/expected/`. Peak resident memory 23 MB. This reproduces the numerical illustration of Section 6,
   which is not evidence for any theorem.
3. No Python file contains an `assert` statement, so no check can be disabled by `python -O`.
4. The LaTeX source was rebuilt on a separate extraction (pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026)); the rebuilt PDF has 6 pages and its text
   equals the text of the shipped candidate PDF.
5. The run changed no shipped file.

The theorems of the note are proved on paper from the external Lean statement cited in README.md; that Lean development
was not rebuilt. Wall times depend on the machine and its load and are not part of any comparison.

## Other runs

- Research CI on GitHub (ubuntu-24.04, CPython 3.14.7) checks `SHA256SUMS` and runs `bash verify/verify.sh quick`
  (X = 200000, output compared exactly); see the repository's Actions page.

This is a replay by the producer, not an independent reproduction.
