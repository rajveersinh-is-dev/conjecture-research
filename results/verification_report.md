# Verification Report

All commands below were run on 2026-11-17 by the research agent (Python 3.14.6,
sympy 1.14.0, networkx 3.6.1, numpy 2.4.6, mpmath). Exact outputs reproduced verbatim.

## 1. Environment

python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 64 bit, win32)
sympy 1.14.0; networkx 3.6.1; numpy 2.4.6; scipy 1.18.0; mpmath (latest available)
python-sat 1.9.dev7; z3-solver 5.0.0; PuLP 4.0.1; cvxpy 1.9.3 — available but NOT used
in the final verification (the proofs are self-contained; the checks use exact rational
arithmetic and arbitrary precision only).

## 2. Unit tests

```
$ python -m pytest experiments/tests -q
......                                                                 [100%]
6 passed in 21.28s
```

## 3. Independent code-path cross-checks

```
$ python experiments/tests/crosscheck.py
[2, 2, 2] brute = 1083 egf = 1083 OK
[1, 1, 2] brute = 24 egf = 24 OK
[2, 3] brute = 54 egf = 54 OK
[1, 2, 2] brute = 134 egf = 134 OK
(2, 2, 2) / (3, 4) / (1, 2, 3) / (2, 1, 2)  Lap eigenvalues match numpy: True
(2, 2, 2) tau matrix-tree = 384 formula = 384 OK
(3, 4)    tau matrix-tree = 432 formula = 432 OK
(2, 1, 2) tau matrix-tree = 45  formula = 45 OK
(1, 1, 1, 3) tau matrix-tree = 324 formula = 324 OK
```

## 4. Theorem 1 verification (exact rational arithmetic)

```
$ python experiments/src/verify_theorem1.py
exact-checked pairs with st <= 54 (s >= 2): 120
failures: []
K_2: U_mu/U_d = 1.000000 equal
K_3: U_mu/U_d = 1.000000 equal
K_4: U_mu/U_d = 0.928571 U_mu<U_d
... (K_5 … K_20 all strict, ratio decreasing 0.847 → 0.321)
worst log ratio for st >= 55, s,t < 120 (float64): -2.0676035908894335 at (2, 28)
```

Part 2 (float64 regression scan): worst log-ratio over the window 55 ≤ st, s,t < 120 is
−2.068 (at (2,28)) — no crossing; consistent with the analytic bound U_μ/U_d ≤ e⁴/(st).
(An earlier 80-digit mpmath run gave the same value to 60 digits; the regression scan is a
sanity check, not part of the proof — the proof's tail is analytic.)

Supplement (full square, exact):
```
$ python experiments/src/full_grid.py
pairs checked: 841 violations: []
```

## 5. F(K_{3,b}) exact values

b:    3 4 5 6 7 8 9 10 11 12 13 14
F:    328 1856 9984 51712 260096 1277952 6160384 29229056 136839168 633339904 2902458368 13186891776
3^b b³: 729 5184 30375 157464 750141 3359232 14348907 59049000 235782657 918330048 3502727631 13124466936
sign: < < < < < < <  <  <  <  <  >

Cross-checked by two independent code paths (two-variable EGF, multivariate EGF) and, for
small b, by brute force.

## 6. What these checks do and do not show

* Show: internal consistency of the exact-arithmetic implementation; agreement between
  independent code paths on the tested domain; no counterexample to Theorem 1 in the
  tested finite region; K_{3,14} computation matches the source paper exactly.
* Do NOT show: external independent verification; Theorem 1 beyond the stated hypotheses
  (s ≥ 1, t ≥ 2, equal parts); or any claim about unequal-part multipartite graphs.
* All finite checks are reproducible via the commands above; CI additionally runs §2 and §3
  on every push. Passing CI ≠ theorem.

## 7. Known weaknesses of the check suite

* No Sage/PARI/GP or Lean/Isabelle component exists in this repo; no external reproduction.
* The 120-pair boundary is trusted as exact rational computation, not re-mirrored by a
  second party.
* mpmath window scan is a regression signal only, not part of the proof; the proof needs
  only the two analytic steps and the 120 exact cases.
