# Guide to the research package

This package is a six-page note showing that three classical theorems on Euclidean rings, previously
proved only under generalized Riemann hypotheses, hold unconditionally relative to the December 2026
Lean proof of the extended Riemann hypothesis (ERH) for every number field: Weinberger's theorem (a
ring of integers with infinitely many units is Euclidean if and only if it is a principal ideal
domain), Lenstra's S-integer version with the smallest Euclidean algorithm, and Lenstra's Euclidean
ideal class theorem (for S = S_infinity). The note is AI-assisted, internally checked, not peer
reviewed and not formalised; its theorems depend on the correctness and statement fidelity of the
external Lean development, which was not rebuilt here.

Version 0.1.0-candidate, doi:[10.5281/zenodo.25540640](https://doi.org/10.5281/zenodo.25540640). Release records: [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md) (what was replayed), [RESEARCH_GATES.json](RESEARCH_GATES.json) (dated prior-art searches and open limitations), [CITATION.cff](CITATION.cff). [SHA256SUMS](SHA256SUMS) lists every file of the release except itself.

## Where to start

- [The note (PDF)](paper/weinberger.pdf), with [LaTeX source](paper/weinberger.tex) and a machine-readable [reference list](paper/refs.bib). Section 1 states Theorems A, B and 1; Section 2 quotes the Lean statement; Section 7 gives the dependencies and status.
- [README.md](README.md): plain statement of the results, the exact Lean dependency (repository, commit, file paths and SHA-256), the sources not read, and how to run the illustration.
- [CLAIM_BINDING.md](CLAIM_BINDING.md): each theorem, its exact hypotheses, where it is proved and which inputs it uses.
- [PRIOR_ART.md](PRIOR_ART.md): the dated prior-art sweep of 22 December 2026 and the hypotheses of each source.

## Structure of the argument (note section numbers)

1. Section 2: the Lean statement gives the Riemann hypothesis for the Dedekind zeta function of every number field. With Lagarias–Odlyzko (Lemma 2) and Hensel's bound (Lemma 3) this yields Proposition 4, a split-prime count in the Kummer fields L_n = K(zeta_n, W^(1/n)) with square-root error.
2. Section 3: Theorem 1, Hooley's argument over K (small, medium, large and very large primes) plus Lenstra's Lemma (3.2), gives the density of primes with prescribed Frobenius at which W generates the residue field's unit group. Remark 5 combines it with Lenstra's unconditional non-vanishing theorem; Remark 6 explains why a zero-free strip would not suffice for this route.
3. Section 4: Theorem A follows Lenstra's proof of Theorem (9.1), which uses the hypothesis only through Corollary (4.8), now supplied by Remark 5.
4. Section 5: Theorem B combines Theorem 1 (with the Hilbert class field) with Graves's unconditional criterion.
5. Section 6: Corollary 7 and a numerical illustration for Q(sqrt 14) (not evidence).

## Code

- [verify/check.py](verify/check.py): the illustration of Section 6, standard library only, no `assert`.
- [verify/verify.sh](verify/verify.sh): runs it with `-I -B -O` and compares with [verify/expected/](verify/expected/) (`quick`: X = 200000; `full`: also X = 2000000).

## Scope and limits

Weinberger (1973) and Cooke–Weinberger (1975) were not read; the note does not depend on them, and the Cooke–Weinberger division-chain theorems are not claimed. Theorem B is proved for S = S_infinity only. No new idea and no priority are claimed. Licences: [LICENSE.md](LICENSE.md).
