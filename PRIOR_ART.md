# Prior-art sweep (22 December 2026)

A dated search of limited scope, recorded to show what was checked. A negative search is not proof of novelty,
and no priority is claimed.

## Question

Does any source already claim, unconditionally (from the December 2026 Lean proof of the extended
Riemann hypothesis or otherwise), that for every number field with infinitely many units the ring of
integers is Euclidean if and only if it is a principal ideal domain; or Lenstra's S-integer version
(Theorem (9.1) of Lenstra 1977); or Lenstra's Euclidean ideal class theorem (Proposition (2.2) of
Lenstra 1979)?

## Where we looked (22 December 2026)

| Corpus | Queries | Finding |
|---|---|---|
| The Alpöge–Anonymous–Claude release, readable edition (github.com/AndrewVSutherland/alpoge-anon-claude at d4095ece), whole tree including the compressed explorer data | Weinberger, Lenstra, Motzkin, Cooke, class number one, IsEuclidean, Euclid, PID, principal ideal, primitive root, Kummer, Artin | No Euclidean-ring statement or theorem. "Euclid" hits are Euclidean spaces and geometry and Mathlib `EuclideanDomain` lemmas for Z and polynomials; none concerns rings of integers. The list of further theorems has no Euclidean, Artin primitive-root or class-number item. |
| Related Lean repositories: leanprover-community/riemann-hypothesis, lsernau/grh-lean, a mirror of the release, TWildberger/alpoge-fc-bridges, google-deepmind/formal-conjectures | Euclid, Weinberger, Lenstra | No Euclidean-ring entry. The bridges derive the Formal Conjectures ERH statement and Hooley's Artin result over Q, not Euclidean rings. |
| arXiv API | Euclidean with GRH, ERH, Weinberger, "Riemann hypothesis", unconditional; "Euclidean ideal"; titles with Euclidean in math.NT | Nothing after 3 December 2026 claims Weinberger's theorem. Closest: Grobner, arXiv 2610.24900 (v3, 3 December 2026), totally real abelian fields of class number one. Also read: Adajar–McGown–Pollack–Treviño 2610.25793, Cardon 2610.24309, Lemmermeyer 2608.23216, Matsuno 2607.01703 (under GRH), Bagger 2610.30621. |
| Hexagon (all result pages) | Euclidean, ring of integers, Lenstra, norm-Euclidean, unit rank, Kummer, Weinberger; phrase queries | None of about 360 works concerns Euclidean rings of integers; the written ERH/Artin account (Hexagon 2612.04370) does not mention them. |
| Zenodo | Weinberger and Euclidean; Euclidean with ERH, GRH, Alpöge; Lenstra and Euclidean | Only Blem, Zenodo 10.5281/zenodo.23373238 (14 October 2026): solvable fields of prime degree, unit rank at least 3 unconditional, the rest conditional on other preprints. |
| GitHub repositories and code | "Weinberger Euclidean", "Euclidean ERH", "Euclidean ideal class", "IsEuclidean ERH", "EuclideanDomain NumberField ERH" and similar | Only the repository accompanying Blem's preprint (last push 14 October 2026) and two unrelated projects (biquadratic class numbers; idoneal numbers). |
| openai/math (CONTENTS.md, 20 December 2026) | Euclidean ring, Weinberger, Lenstra, Motzkin | No entry. |
| OpenAlex, works citing Weinberger 1973, Lenstra 1977 and 1979, Cooke–Weinberger 1975 and Harper–Murty 2004 since June 2025 | citation lists | Only Grobner, Cardon, Adajar et al., Matsuno and older-scope papers concern Euclidean rings; none claims the theorem. |
| Evidence Press catalogue (feed.json, 438 releases) | Euclidean ring, domain, algorithm or ideal; Weinberger; Lenstra; Artin's conjecture; primitive root; Riemann hypothesis; Dedekind zeta | No overlapping release (the one Weinberger match concerns Dirichlet eigenvalue ratios). |

## Hypotheses, source by source

- **Lenstra 1977** (Invent. Math. 42, read in full): Theorem (3.1) assumes, for every squarefree n, the
  Riemann hypothesis for the zeta function of L_n = K(zeta_n, W^(1/n)); Theorem (9.1) assumes it for
  K(zeta_n, R_{S'}^{*1/n}) for every finite S' in S. The proof of (9.1) uses the hypothesis only
  through Corollary (4.8); the case F = K, C = {id} of (3.1) is quoted from Cooke–Weinberger.
- **Lenstra 1979** (Astérisque 61, read in full): Proposition (2.2) assumes the Riemann hypothesis for
  the zeta functions of K(zeta_n, R^{*1/n}); its proof is only indicated.
- **Graves 2013** (J. Number Theory 133; arXiv 1008.2479): Theorem 2 is unconditional.
- **Weinberger 1973 and Cooke–Weinberger 1975: not read.** As reported by Lenstra 1977 and by the
  surveys of Moree and Lemmermeyer, their hypotheses are again the Riemann hypothesis for Dedekind zeta
  functions of Kummer fields over K. The note does not depend on either paper.

All the hypotheses are the Riemann hypothesis for Dedekind zeta functions of number fields. The Lean
statement covers every number field. Grobner's v3 remark that the then-available claims (for totally
real and CM fields only) did not suffice concerns statements narrower than the one used here.

## Closest prior work

- Harper–Murty (2004) and Murty–Petersen (2013): unconditional for unit rank at least 4 under Galois
  conditions, and for special families.
- Grobner, arXiv 2610.24900v3: unconditional for totally real abelian fields of class number one.
- Blem, Zenodo 10.5281/zenodo.23373238: solvable fields of prime degree.
