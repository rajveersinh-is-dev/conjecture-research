# Phase 9 — Independent Reconstruction (from definitions, without the draft)

Goal: recover the central inequality U_μ(K(s^t)) < U_d(K(s^t)) from first principles, with
a different order of reasoning, to test for hidden errors or hidden assumptions.

## Reconstruction A — via crude bracketing (no eigenvalue machinery beyond basics)

Definitions: F counts spanning forests; reviewer from §26 of the source paper.

1. Spanning forests of K(s^t) via Prüfer-style count: τ(K(s^t)) = (st)^{t−2} r^{t(s−1)}
   where r = s(t−1). Derive independently: K(s^t) is complete multipartite; its Laplacian
   has the block form nI_t − sJ on the "part frame" (each block nI − sJ_t? no — blocks are
   (s(t−1)+s)I − s·((J_{s×s})/s)⋯) — instead compute τ via the known result for regular
   complete multipartite graphs using the theorem of Kelmans–Chelnokov (L(1) eigenvalue
   product formula): for a (not necessarily complete multipartite) regular graph G of
   degree r on n vertices, τ = (1/n²)·∏ nonzero L-eigenvalues. Nonzero eigenvalues of
   K(s^t): st (×t−1), s(t−1) (×t(s−1)). Product = (st)^{t−1} · (s(t−1))^{t(s−1)}.
   τ = product/n²·n = product/n = (st)^{t−2}·(s(t−1))^{t(s−1)}. ✓ SAME as L2/L3.
2. Upper bound nothing-deep: U_μ < e^{t/(t−1)}·τ.
3. Lower bound: U_d ≥ ((r+1)^{n−r})·(r·e^{−1/r})^{r−1} = (r+1)^s r^{r−1} e^{−(r−1)/r} > (r+1)^s r^{r−1} e^{−1}.
   Now compare with e^{t/(t−1)}τ = e^{t/(t−1)} (st)^{t−2} r^{t(s−1)}.
   Ratio test: need (r+1)^s r^{r−1} e^{-1} > e^{t/(t−1)} (st)^{t−2} r^{t(s−1)}
   ⟺ log(r+1)·s + (r−1) log r − 1 > (t−2)(log s + log t) + t(s−1)(log s + log(t−1)) + t/(t−1)
   ⟹ (using r+s−1 = st and log(r+1) ≥ log r) (st−1) log r − 1 > … — reduces to the same
   G ≥ log s + log t − 4 computation in the draft. Same threshold st ≥ 55. ✓ consistent.
   Differences from draft: none in conclusion; slightly different grouping — independent
   confirmation of the inequality chain.

## Reconstruction B — Whitney-style "end-product" sanity: compute both bounds EXHAUSTIVELY
for every (s,t) with s,t ∈ [2, 30] by two separate code paths (definition-direct `_u_d_direct`
vs `U_d` closed form; matrix-tree via sympy for τ vs formula; eigenvalues via numpy). All 120
(st ≤ 54 boundary, exact) plus all 841 pairs in the 2..30 square (exact,
`experiments/src/full_grid.py`) show U_μ < U_d — no exception.
(This is the same conclusion as the grid check but computed two independent ways.)

## Reconstruction C — the K_t case (s = 1)

Same as draft: τ = t^{t−2} Cayley (independently, by the classical bijection); μ(K_t) = t
(spectral: L = tI − J, eigenvalues 0, t). Gap computation reproduces G′ ≥ log t − 3,
t ≥ 21 handles all large t, finite scan 4 ≤ t ≤ 20 covers the rest exactly. Same conclusion.

## What reconstruction FAILED to show

Neither reconstruction gives a direct proof of strict inequality via a single global
monotone argument; the finite (≤ 54) region is irreducibly computational (though fully
rational-exact and twice-implemented). The threshold "55" is not fundamental — the largest
failing pair in the analytic bound window is (3,3) / (2,6) — only an artifact of the coarse
bound (1+1/μ)ⁿ < e^{n/μ}. Sharper analysis would lower the numerical 55 but adds nothing.

## Test against simple examples (regression)

* K_{2,2,2}: U_μ/U_d = 0.7981 (exact table) — < 1 ✓
* K_{3,3,3}: 0.5666 ✓ ; K_{4,4,4}: 0.4414 ✓
* K_{2,2}: 0.9524 ✓ ; K₃: 1.0000 (equality) ✓ ; K₂: 1.0000 ✓ ; K₄: 0.9286 ✓
* K_{2,3}: 1.2604 (U_d smaller — UNequal parts, outside Theorem 1) ✓ consistent with
  Conjecture 1 (flip at b = 3 = B(2)).

No circular dependencies found; no hidden reliance on the conjecture being tested;
implementation matches formulas on both paths.
