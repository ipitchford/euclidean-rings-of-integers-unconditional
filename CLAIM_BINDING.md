# Claim binding

Numbers are those of the final build of `paper/weinberger.tex` (6 pages). "ERH" means the Lean statement
`ExtendedRiemannHypothesis.Statement` at commit `d4095ece07abc1a29b3b774a14932f72dc158b13` of
https://github.com/AndrewVSutherland/alpoge-anon-claude (Section 2 of the note; see README.md). Every
claim below is unconditional only relative to the correctness of that Lean development and the fidelity
of its statement; nothing here is peer reviewed or formalised.

| Claim | Exact hypotheses | Where proved | Inputs used |
|---|---|---|---|
| Proposition 4 (split-prime count): pi_1(x; L_n/K) = Li(x)/[L_n:K] + O_{K,W}(x^{1/2} log(nx)) | ERH; W in K^* finitely generated of rank r >= 1; n squarefree; x >= 2 | Section 2, Proposition 4 and its proof (pp. 2–3) | Lemma 2 (Lagarias–Odlyzko, conditional on RH for zeta_L, supplied by ERH), Lemma 3 (Hensel's discriminant bound, via Serre), Kummer theory |
| Theorem 1 (density of M(K,F,C,W)): natural density a = lim a_n; for F = K, C = {id}, a = sum mu(n)/[L_n:K] and error O_{K,W}(x log log x / log^2 x) | ERH; W finitely generated, rank >= 1; F/K finite Galois; C a union of conjugacy classes | Section 3 (pp. 3–4): case F = K, C = {id} (small, medium, large and very large primes), then general F, C | Proposition 4; Lenstra 1977 unconditional facts (L1) Lemma (2.5), (L2) (5.1), (5.2), (5.6), (5.10), (L3); Brun–Titchmarsh (Montgomery–Vaughan); Mertens; Chebotarev density theorem; Lenstra Lemma (3.2) |
| Remark 5 (non-vanishing; Lenstra's Corollary (4.8) without GRH): under (2), M is infinite (of positive density) iff C is not contained in the union of Gal(F/L_ell) over ell with L_ell in F | ERH; W satisfying (2) (no q > 1 with W in K^{*q}) | Remark 5 (p. 4) | Theorem 1; Lenstra 1977 Theorem (4.1) (unconditional, Sections 5–7 of that paper) |
| Theorem A (Weinberger; Lenstra (9.1)): R_S a PID with #S >= 2 implies R_S Euclidean with smallest algorithm theta(x) = sum ord_p(x) n_p; O_K with infinitely many units is Euclidean iff PID | ERH; #S >= 2; R_S a PID (S may be infinite) | Section 4 (pp. 4–5) | Remark 5 with W = R_S^*, F the S-ray class field mod R_S c; Samuel 1971 (lower bound for the smallest algorithm); Hecke's theorem on primes in ray classes; Lenstra 1977 (9.11)–(9.15) (unconditional); reduction from infinite S to finite S' |
| Theorem B (Lenstra (2.2) for S = S_infinity): for O_K^* infinite, a nonzero ideal c is Euclidean iff [c] generates Cl_K; O_K has a Euclidean ideal iff Cl_K is cyclic | ERH; O_K^* infinite; S = S_infinity only | Section 5 (p. 5) | Lenstra 1979 Theorem (1.6) (Euclidean implies generates, unconditional); Graves 2013 Theorem 2 (unconditional criterion); Theorem 1 and Remark 5 with F the Hilbert class field |
| Corollary 7 (a) UFD with infinite unit group implies Euclidean (so the possible exceptional fields in Narkiewicz 2007 do not exist); (b) R_S a PID with finite S, #S >= 2, is Euclidean, e.g. O_K[1/m] for imaginary quadratic K of class number one and m > 1; (c) cyclic Cl_K: every generator class is Euclidean | ERH; as stated | Section 6 (p. 5) | Theorems A and B |
| Illustration (not evidence): for K = Q(sqrt 14), eps = 15 + 4 sqrt 14, among split q <= 2·10^6, eps is primitive at 27,917 of 74,437 (0.375); none for q = ±1 mod 8 | none (finite computation) | Section 6 (p. 5) | `verify/check.py`, outputs in `verify/expected/` |

Not claimed: the division-chain theorems of Cooke–Weinberger (1975); Theorem B for general S; any
statement under a zero-free strip weaker than ERH (Remark 6 explains why this route needs full ERH);
any priority.

Equation numbers: (1) the tail bound in Section 3; (2) condition (4.7) of Lenstra, used in Remark 5,
Theorem A and Theorem B; (3) Graves's growth condition in Section 5.
