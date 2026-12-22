# Weinberger's Euclidean theorem, unconditionally (relative to the Lean extended Riemann hypothesis)

In 1973 Weinberger proved, assuming generalized Riemann hypotheses, that the ring of integers of a
number field with infinitely many units is Euclidean if and only if it is a principal ideal domain.
Lenstra (1977) extended this to rings of S-integers with at least two places in S and found the
smallest Euclidean algorithm, and stated (1979) the analogue for Euclidean ideal classes. Every one
of these results assumes the Riemann hypothesis for the Dedekind zeta functions of the Kummer fields
K(zeta_n, W^(1/n)).

In December 2026 Alpöge, an anonymous collaborator and Claude released a Lean proof of the extended
Riemann hypothesis (ERH) for the Dedekind zeta function of every number field. This note records the
consequence: the three theorems above hold without any unproved hypothesis, relative to that formal
proof.

[Read the note (PDF, 6 pages)](paper/weinberger.pdf) or [its LaTeX source](paper/weinberger.tex).

## What is proved

- **Theorem A** (Weinberger; Lenstra 9.1). If #S >= 2 and the ring of S-integers R_S is a principal
  ideal domain, then R_S is Euclidean, and its smallest Euclidean algorithm is
  theta(x) = sum over primes p outside S of ord_p(x) n_p, with n_p = 1 if the S-units map onto
  (R_S/p)^* and n_p = 2 otherwise. In particular, if K is neither Q nor imaginary quadratic, the ring
  of integers O_K is Euclidean if and only if it is a principal ideal domain.
- **Theorem B** (Lenstra 2.2, for S = S_infinity). If O_K has infinitely many units, a nonzero ideal c
  is Euclidean if and only if its class generates the class group; so O_K has a Euclidean ideal if
  and only if the class group is cyclic.
- **Theorem 1** (density). For a finitely generated W in K^* of positive rank, a finite Galois F/K and
  a union C of conjugacy classes, the primes p with Frobenius in C at which W generates (O_K/p)^*
  have natural density a (Lenstra's density), with error O(x log log x / log^2 x) when F = K and
  C = {id}. This is the generalized Artin conjecture of Cooke–Weinberger and Lenstra; its proof
  here (Hooley's argument over a number field) is derived directly from the Lean statement.
- **Corollary 7.** Consequences: every UFD ring of integers with infinitely many units is Euclidean;
  for example O_K[1/m] is Euclidean for every imaginary quadratic K of class number one and every
  integer m > 1; every generator class of a cyclic class group is Euclidean.

No new idea is claimed. The content is the check that the published hypotheses are exactly covered
by the Lean statement, a written proof of the one analytic input that the literature takes from
Cooke and Weinberger, and a proof of Lenstra's Euclidean ideal class theorem (stated in 1979 with the
proof only indicated) by combining that input with an unconditional criterion of Graves (2013).
[CLAIM_BINDING.md](CLAIM_BINDING.md) maps each claim to its hypotheses and to where it is proved.

## The exact dependency

The note uses one external statement, `ExtendedRiemannHypothesis.Statement`, from the
Alpöge–Anonymous–Claude release (statements published 7 December 2026, proofs 12 and 14 December 2026),
as given in the readable edition:

- repository: https://github.com/AndrewVSutherland/alpoge-anon-claude
- commit: `d4095ece07abc1a29b3b774a14932f72dc158b13` (commit date 2026-12-19)
- statement file: `statements/ExtendedRiemannHypothesis.lean`,
  SHA-256 `babfb014ca22748a77c0146d93eb6f8bcc41b66f978052f0078a31bb8d8c477f`
- proof: `projects/14-l-function-zeros/src/Statements/ExtendedRiemannHypothesisProvedB.lean`
  (`ExtendedRiemannHypothesisProofB.theoremProved`),
  SHA-256 `15ecd741bcb622d4652b7c1b6dfd444fe4e326283a1262b1703ac22a38caaad8`
- toolchain: Lean v4.34.1, Mathlib `d13f23b7`

The statement, quoted in full in Section 2 of the note, says that for every number field F there is
an entire function Z equal to (s - 1) zeta_F(s) for Re s > 1 whose zeros with Re s > 0 all have
real part 1/2. Here `NumberField.dedekindZeta` is Mathlib's sum over ideals, the classical Dedekind
zeta function. The statement is quantified over every number field, Galois or not, so it covers the
Kummer fields K(zeta_n, W^(1/n)) and their composita with ray class fields, which are in general neither
abelian nor Galois over Q, nor totally real or CM. Only the Riemann hypothesis for Dedekind zeta
functions is used; no Hecke or Artin L-function enters.

**The Lean project was not rebuilt here.** The edition's `VERIFICATION.md` reports that the proof
passes all its checks and depends only on the axioms `propext`, `Classical.choice` and `Quot.sound`.
The theorems of this note are therefore unconditional only relative to the correctness of that Lean
development and the fidelity of its statement to the classical ERH (checked here for the definition
of zeta_F and the quantifiers).

## Sources not read

Weinberger (1973) and Cooke–Weinberger (1975) were not read. Their hypotheses are recorded from
Lenstra (1977), who states and uses them precisely, and from survey accounts. **The note does not
depend on either paper:** Theorem A is obtained as the case of Lenstra's Theorem (9.1), whose proof
uses the Riemann hypothesis only through Lenstra's Corollary (4.8), and the analytic input that Lenstra
quotes from Cooke–Weinberger is re-proved in Theorem 1. The division-chain theorems of Cooke–Weinberger
are not claimed. Theorem B is proved for S = S_infinity only.

## Status and assurance

- Written with AI assistance and checked internally: the hypotheses of every cited source that was
  read were checked against the Lean statement, and the written proofs were read in an adversarial
  review by a separate AI model (verdict: correct with six minor, fixable gaps; all six fixed).
- Not peer reviewed. Not formalised: the proofs in this note are on paper only; the only formal
  ingredient is the external Lean statement above.
- Prior-art sweep of 22 December 2026: [PRIOR_ART.md](PRIOR_ART.md). No priority claim. Earlier
  unconditional results for special families: Harper–Murty (2004), Murty–Petersen (2013), Grobner
  (arXiv 2610.24900, totally real abelian fields), Blem (Zenodo, 2026, solvable fields of prime degree).

## The illustration (not evidence)

[verify/check.py](verify/check.py) counts, for K = Q(sqrt 14) and the fundamental unit
15 + 4 sqrt 14, the split primes q at which the unit is a primitive root modulo a prime above q
(Section 6 of the note). It illustrates the entanglement that Lenstra's density accounts for; it is
not evidence for any theorem. Standard library only, no `assert`, safe under `python -O`.

```sh
PYTHON=python3 bash verify/verify.sh quick   # X = 200000
PYTHON=python3 bash verify/verify.sh full    # also X = 2000000, the figures quoted in the note
```

Each run is compared exactly with [verify/expected/](verify/expected/); the timing lines printed
by the script are not compared. On the reference machine (Apple M2, CPython 3.14.7, one thread)
`full` takes about one second.

## Files

[AI_INDEX.md](AI_INDEX.md) guides the package; [CLAIM_BINDING.md](CLAIM_BINDING.md) maps the claims;
[PRIOR_ART.md](PRIOR_ART.md) records the dated prior-art sweep; [ENVIRONMENT.md](ENVIRONMENT.md) records
versions; [paper/refs.bib](paper/refs.bib) is a machine-readable copy of the reference list;
[SHA256SUMS](SHA256SUMS) lists file digests (`shasum -a 256 -c SHA256SUMS`).

## Licence

Text and data: CC0-1.0. Code: MIT ([licences/MIT.txt](licences/MIT.txt)). Fonts embedded in the PDF
keep their own licences; see [LICENSE.md](LICENSE.md). Author: Anonymous (Evidence Press).

Version 0.1.0-candidate · doi:[10.5281/zenodo.25540640](https://doi.org/10.5281/zenodo.25540640) · release records: [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md), [RESEARCH_GATES.json](RESEARCH_GATES.json), [CITATION.cff](CITATION.cff)
