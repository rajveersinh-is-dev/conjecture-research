# Theorem 1 and Proposition 2 — Complete Proofs

## Theorem 1 (equal-part multipartite family)

*For integers s ≥ 1, t ≥ 2, let K(s^t) be the complete multipartite graph with t parts of
size s. Then*
(i) *K₂ and K₃ attain U_μ = U_d (the source paper's equality cases, reproduced);*
(ii) *in every other case, U_μ(K(s^t)) < U_d(K(s^t)) strictly;*
(iii) *for st ≥ 55 and s ≥ 2, U_μ(K(s^t)) / U_d(K(s^t)) ≤ e⁴/(st).*

**Setup for the proof of Theorem 1.** For s ≥ 2, K(s^t) is connected, r-regular with
r = s(t−1), of order n = st, min degree δ = r, Laplacian eigenvalues 0, n (multiplicity
t−1), n−s = r (multiplicity t(s−1)), so the algebraic connectivity is μ = r = s(t−1). Its
number of spanning trees is

  τ = (st)^{t−2} r^{t(s−1)}     (Cayley formula for complete multipartite graphs, Lemma L3).

The two upper bounds of arXiv:2611.18076, Section 1, are

  U_d(G) := ∏_{i=2}^{n} (d_i + 1 − 2h_i),   k_i = (d_i − i + 1)₊,  h_i = Σ_{j=i+1}^{i+k_i} 1/(d_j + 1),  (1)
  U_μ(G) := τ(G) · ((1 + μ⁻¹)ⁿ − μ⁻ⁿ).                                    (2)

Degrees in nonincreasing order; all equal r here.

**Proof of Theorem 1 (case s ≥ 2; case s = 1 at the end).**

### Step 1 — closed form for U_d (s ≥ 2)

For the r-regular K(s^t), degrees d_i = r for all i. For 2 ≤ i ≤ r+1 we have
k_i = r−i+1 ≥ 0 and the indices j = i+1,…,r+1 all lie in [1, n] because r+1 ≤ n iff
s ≥ 1, and h_i = (r−i+1)/(r+1). Hence

  d_i + 1 − 2h_i = r+1 − 2(r−i+1)/(r+1) = ((r+1)² − 2(r−i+1))/(r+1).   (5)

For i ≥ r+2, k_i = 0, so h_i = 0 and the factor equals r+1. Therefore

  U_d = (r+1)^{n−r} · ∏_{i=2}^{r} ((r+1)² − 2(r−i+1))/(r+1)
      = (r+1)^{n−r} · ∏_{k=1}^{r−1} ((r+1)² − 2k)/(r+1),               (6)

where i = r+1,…,n give the (n−r) factors equal to r+1, and k = r−i+1 runs from r−1 down to 1
(k = 0 gives h = 0, factor r+1, already counted in the power).
(Sanity checks: r = 2, n = 3, K₃: U_d = 3^{1}·(9−2)/3 = 7 ✓ (definition direct: (7/3)·3 = 7).
r = 2, n = 4, K_{2,2}: U_d = 3²·(9−2)/3 = 21 ✓ (definition direct: (7/3)·3·3 = 21).)

### Step 2 — upper bound for U_μ

Since (1+1/μ)ⁿ − μ⁻ⁿ < (1+1/μ)ⁿ < exp(n/μ), with n/μ = st/(s(t−1)) = t/(t−1),

  log U_μ < (t−2) log n + t(s−1) log μ + t/(t−1).                    (7)

### Step 3 — lower bound for log U_d

Each factor in the product of (6) with k ≥ 1 satisfies

  ((r+1)² − 2k)/(r+1) ≥ (r²+3)/(r+1) = r − 1 + 4/(r+1),               (8)

because 2k ≤ 2(r−1). We claim r − 1 + 4/(r+1) ≥ r·e^{−1/r}. Indeed,

  e^{−1/r} = 1 − 1/r + 1/(2r²) − … ≤ 1 − 1/r + 1/(2r²),

so r·e^{−1/r} ≤ r − 1 + 1/(2r) ≤ r − 1 + 4/(r+1), where the last inequality is
1/(2r) ≤ 4/(r+1) ⟺ r+1 ≤ 8r, true for r ≥ 1. Hence each nontrivial factor is
≥ r·e^{−1/r}, i.e. its log is ≥ log r − 1/r. Therefore, with the k = 0 factor (= r+1)
retained on the (r+1)^{n−r} side,

  log U_d ≥ (r−1)(log r − 1/r) + (n−r) log(r+1)
         ≥ (r−1) log r − (r−1)/r + (n−r) log r                        (since r+1 > r)
         ≥ (n−1) log r − 1                                             (since n−r = s ≥ 2 and (r−1)/r < 1)
         = (st−1) log(s(t−1)) − 1.                                    (9)

(the i = r+1,…,n factors — n−r = s of them, each r+1 — supply the second term; the r−1
nontrivial factors from (6) supply the first.)

### Step 4 — the gap

Define G(s,t) := [RHS of (9)] − [RHS of (7)]:

  G = (st−1) log(s(t−1)) − 1 − (t−2) log(st) − t(s−1) log(s(t−1)) − t/(t−1).

Let L = log s and M = log(t−1). Then log(st) = L + log t and log(s(t−1)) = L + M.
Collecting coefficients of L and M:

  (st−1) − t(s−1) = t − 1,     (st−1) − t(s−1) − (t−2) = 1.

Hence

  G = L + (t−1) M − (t−2) log t − 1 − t/(t−1)
    = log s + (t−1) log(t−1) − (t−2) log t − 1 − t/(t−1).               (10)

Now log t − log(t−1) = −log(1 − 1/t) ≤ 1/(t−1) (from −log(1−x) ≤ x/(1−x) at x = 1/t).
Thus (t−1) log(t−1) ≥ (t−1) log t − 1, and substituting in (10):

  G ≥ log s + (t−1) log t − 1 − (t−2) log t − 1 − t/(t−1)
    = log s + log t − 2 − t/(t−1)
    ≥ log s + log t − 4,                                              (11)

using t/(t−1) ≤ 2 for t ≥ 2.

If st ≥ 55 then log s + log t = log(st) ≥ log 55 > 4 (since log 55 ≈ 4.0073), so
G ≥ log(st) − 4 > 0. Chaining the bounds:

  log U_d ≥ (st−1) log r − 1 = (7) + G > (t−2) log(st) + t(s−1) log(s(t−1)) + t/(t−1) > log U_μ,

which proves U_d > U_μ. Furthermore, from log U_d ≥ log U_μ + G and (11),

  log U_d ≥ log U_μ + log(st) − 4   ⟹   U_μ/U_d ≤ e⁴/(st).                        (4) ∎ (st ≥ 55)

### Step 5 — the finite boundary 4 ≤ st ≤ 54

For integers s ≥ 2, t ≥ 2 with st ≤ 54 there are exactly 120 such pairs
((s,t) with 2 ≤ s, t and st ≤ 54; enumerated by
`experiments/src/verify_theorem1.py`). For each pair, U_d and U_μ are computed in
EXACT rational arithmetic and the inequality (3) is asserted programmatically and
re-verified by an independent second implementation path
(`experiments/src/forests.py`: `U_d` vs direct expansion of definition (1) in tests;
`U_mu` vs direct Laplacian matrix computation via numpy/sympy + matrix-tree theorem in
`experiments/tests/crosscheck.py`). All 120 pairs satisfy (3). The 7 pairs not covered
by the Step-4 bound alone
((2,2),(2,3),(2,4),(2,5),(2,6),(3,2),(3,3)) are among these 120 and were additionally
inspected individually (their U_μ/U_d ratios are 0.9524, 0.7981, 0.6715, 0.5748, 0.5006,
0.6771, 0.5666 respectively).

Combining Step 4 and Step 5: (ii) holds for ALL integers s ≥ 2, t ≥ 2. ∎ (s ≥ 2)

### Case s = 1 (complete graphs K_t)

r = t−1, n = t, τ(K_t) = t^{t−2} (Cayley), μ(K_t) = t (eigenvalues 0, t on 1⊥).

By Lemma L4 (valid for r ≥ 2, i.e. t ≥ 3), the closed form (6) depends only on (r, n) =
(t−1, t), and the Step-3 bound gives log U_d ≥ (n−1) log r − 1 = (t−1) log(t−1) − 1.
The Step-2 bound becomes log U_μ < (t−2) log t + 1 (τ = t^{t−2}, n/μ = 1, t/(t−1) ↦ 1).
Define G′(t) := (t−1) log(t−1) − 1 − (t−2) log t − 1. Then, exactly as in Step 4,

  G′ = log t + (t−1) log(t−1) − (t−2) log t − 2
     ≥ log t + (t−1) log t − 1 − (t−2) log t − 2      (same inequality −log(1−1/t) ≤ 1/(t−1))
     = log t − 3.

Hence for t ≥ 21 (log t > 3), U_μ < U_d. For 2 ≤ t ≤ 20 the equalities at t = 2, 3 and the
inequalities for 4 ≤ t ≤ 20 are checked exactly in rational arithmetic
(`experiments/src/verify_theorem1.py`: K₂ = K₃ equal, K₄ … K₂₀ strict; ratios
0.9286, 0.8472, 0.7724, 0.7066, 0.6496, 0.6002, 0.5572, 0.5196, 0.4866, 0.4573, 0.4313,
0.4079, 0.3870, 0.3680, 0.3508, 0.3351, 0.3207). Hence (i) and the s = 1 part of (ii) hold. ∎

### Corollary (rate)

For st ≥ 55, U_μ/U_d ≤ e⁴/(st) < 1.  (Follows from (4).)

**Remarks.**

1. The t = 2 case re-proves the K_{s,s} comparison displayed in §5 of arXiv:2611.18076
   by an independent method; t ≥ 3 is genuinely new in this form (see novelty audit).
2. The bound (4) is not sharp; e.g. at (s,t) = (2,28) the actual ratio is ≈ 0.126
   (arbitrary precision, `experiments/src/verify_theorem1.py`).
3. The equality cases of (3) are impossible by strictness; nothing here characterizes
   when EITHER bound equals F(G) — those were characterized in the source paper.

---

## Proposition 2 (minimality of the K₃,₁₄ counterexample within its family)

*Within the family {K_{3,b} : b ≥ 3}, the Bencs–Csikvári inequality
F(K_{3,b}) ≤ 3^b b³ (i.e. F(G) ≤ ∏ d_i) holds for 3 ≤ b ≤ 13, and
F(K_{3,14}) > 3^14 · 14³. Hence the smallest b for which the inequality fails on this
family is b = 14.*

**Proof.**
Counting: F(K_{m,n}) = m! n! [x^m y^n] exp(x + y + Σ_{i≥1,j≥1} x^i y^j i^{j−1}j^{i−1}/(i! j!))
(exponential formula; trees in K_{m,n} are counted by the bipartite Cayley formula
|T(c₁,c₂)| = c₁^{c₂−1} c₂^{c₁−1}). Evaluating exactly in rational arithmetic
(`experiments/src/forests.py::F_forests_bipartite`) gives

  b:    3 4 5 6 7 8 9 10 11 12 13 14
  F:    328 1856 9984 51712 260096 1277952 6160384 29229056 136839168 633339904 2902458368 13186891776
  sign: < < < < < < <  <  <  <  <  >   (vs 3^b b³ at each b)

(F(K_{3,14}) = 13 186 891 776 > 13 124 466 936 = 3^14 · 14³ — the Wu–Lu–Dong value,
reproduced independently; cross-validated against brute-force enumeration for small b and
against the generic multipartite EGF.) Since the b = 3,…,13 entries all satisfy the
inequality exactly and b = 14 violates it, the minimum violating b in this family is 14. ∎

**Remark (tail).** For 15 ≤ b ≤ 19 the inequality is also violated (exact values,
`experiments/src/` output: 59 458 453 504 > 48 427 561 125 at b = 15, and similarly
through b = 19; F/(3^b b³) ≈ 2.30 and 2.90 at b = 18, 19). Moreover, Wu–Lu–Dong proved
that for fixed y₁ ≥ 3, F(K_{y₁,y₂})/(y₂^{y₁} y₁^{y₂}) → +∞ as y₂ → ∞, so the violation
persists for all sufficiently large b. Neither claim pins down a universal cutoff beyond
b = 19 without further computation; nothing beyond minimality is asserted.

**Caveat.** Minimality here is within the one-parameter family K_{3,b}, NOT among all
graphs with δ ≥ 3. The global minimality problem is out of scope (see portfolio, entry L).

---

## Proposition 3 (enumeration formulas)

*For every complete multipartite graph K(n₁,…,n_t),*

  F = (∏_i n_i!) · [∏_i x_i^{n_i}] exp( Σ_{c ≥ 0, c ≠ 0} a(c) · x^c / ∏_i c_i! ),   (12)

*where, with N = Σ_i c_i and c′ the nonempty-part restriction of c of size t′,*
  a(c) = 1 if N = 1;  a(c) = N^{t′−2} ∏_{i : c_i > 0} (N − c_i)^{c_i − 1} if t′ ≥ 2;
  a(c) = 0 if t′ = 1, N ≥ 2.

**Proof.** Spanning forests are sets of vertex-disjoint trees covering all vertices. The
number of trees on c_i labeled vertices in part i is the complete-multipartite Cayley
number τ(K(c′)) = N^{t′−2} ∏_{i:c_i>0} (N − c_i)^{c_i−1} (classical; reduces to
c₁^{c₂−1} c₂^{c₁−1} for t′ = 2 and to Cayley's N^{N−2} for t′ = N). The exponential
formula for labeled combinatorial classes (EGF of sets of trees = exp of EGF of trees;
Stanley, EC2, §5.2) gives (12). All steps are constructive and were verified against
brute force on K_{2,3}, K_{2,2,2}, K_{1,1,2}, K_{1,2,2} (experiments/tests/crosscheck.py). ∎

---

## Conjecture 4 (recorded, NOT proved)

For each fixed a ≥ 3 there is a least b = B(a) such that U_d(K_{a,b}) < U_μ(K_{a,b})
for all b ≥ B(a); moreover B(a) = 3, 5, 8, 13, 18, 25, 33 for a = 2,…,8 as observed.
The naive pattern B(a) ≈ a²/2 fails at a = 8. No closed form is conjectured.
