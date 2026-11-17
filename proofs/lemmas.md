# Supporting Lemmas

## L1 (bipartite Laplacian spectrum and τ)

L(K_{m,n}) has eigenvalues 0 (×1), m (×n−1), n (×m−1), m+n (×1).
τ(K_{m,n}) = m^{n−1} n^{m−1}.

Proof: the Laplacian of K_{m,n} is [[nI, −J], [−J^T, mI]]; its kernel is spanned by 1;
on the subspace orthogonal to 1 in each part it acts as n (resp. m) times the identity;
the remaining nonzero eigenvalue is m+n (eigenvector n·1_A, −m·1_B). The matrix-tree theorem
gives τ = (1/(m+n)) · m^{n−1} n^{m−1} (m+n) = m^{n−1} n^{m−1}. ∎

## L2 (complete multipartite Cayley formula)

For the complete multipartite graph K(c₁,…,c_t), N = Σ c_i, with t′ ≥ 2 nonempty parts,
the number of spanning trees is a(c) = N^{t′−2} ∏_{i:c_i>0} (N − c_i)^{c_i−1}.

Proof (reduces to L1 and Cayley): for t′ = 2 this is L1's τ formula. The general case is a
classical generalization of Cayley's formula (Moon 1970, "Various proofs of Cayley's formula
for counting trees"; Kelmans–Chelnokov, JCTB 1974). We additionally validated the formula on
small tuples against the matrix-tree theorem (experiments/tests/crosscheck.py), e.g.
a(2,1,1) = 8 as on K_{2,1,1} = K₄ − e (16 − 8 = 8); a(1,1,1) = 3 = number of paths in K₃
covering all three vertices.

Proof of the general formula (sketch, standard): the Laplacian of K(c₁,…,c_t) is block
structured; the characteristic polynomial can be computed explicitly (it is x ∏_i (x−(N−c_i))^{c_i−1}
· (x−N)^{t−1}); the coefficient of x in the characteristic polynomial equals (−1)^{n−1} τ;
reading it off (Δ's trace argument) yields a(c) = N^{t−2} ∏_{i:c_i>0} (N − c_i)^{c_i−1}.
∎ (Secondary/standard derivation included for completeness; numerically validated.)

## L3 (eigenvalue facts used in Theorem 1)

L(K(s^t)) has eigenvalues: 0 (×1), st (×t−1), s(t−1) (× t(s−1)).
Hence μ = s(t−1) for s ≥ 2 (note μ = min{st, s(t−1)} and t ≥ 2).

τ(K(s^t)) = (st)^{t−2} (s(t−1))^{t(s−1)} — direct from L2 (all parts equal).

Proof: each off-diagonal block of L is −J; blockwise diagonalization of the t-dimensional
part representation gives eigenvalues st (vectors constant on all parts, sum-zero across
parts) and zero on the all-ones direction; on each part, vectors orthogonal to 1_{part}
are eigenvectors with eigenvalue st − s = s(t−1). The multiplicity of st is t−1 and of
s(t−1) is t(s−1). ∎

## L4 (U_d for regular graphs — closed form)

For an r-regular graph on n ≥ r+1 vertices, with degrees sorted d₁ ≥ … ≥ d_n = r:

  U_d = (r+1)^{n−r} · ∏_{i=2}^{r} ((r+1)² − 2(r−i+1))/(r+1).

Proof: k_i = d_i − i + 1 = r − i + 1 ≥ 0 iff i ≤ r (for i = r+1, k = 0, so h = 0); then
h_i = Σ_{j=i+1}^{i+r−i+1} (r+1)⁻¹ = (r−i+1)/(r+1). For i ≥ r+1, k_i ≤ 0 so h_i = 0 and the
factor equals r+1; these i = r+1, …, n contribute exactly n − r powers of (r+1).
Substitute in definition (1) of the source.

Checks: K₃ (r = 2, n = 3): (3)^{1} · ((9−2)/3) = 7 ✓. K_{2,2} (r = 2, n = 4):
(3)^{2} · ((9−2)/3) = 21 ✓ (matches direct definition computation).

## L5 (upper bound on (1+1/μ)ⁿ − μ⁻ⁿ)

For μ ≥ 1, n ≥ 2: (1+1/μ)ⁿ − μ⁻ⁿ < e^{n/μ}. Proof: (1+1/μ)^μ < e ⇒ (1+1/μ)ⁿ ≤ e^{n/μ}, and
subtracting a positive number only decreases the left side. ∎

(For Theorem 1's family, n/μ = t/(t−1) ≤ 2.)
