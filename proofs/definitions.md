# Definitions and Conventions

All graphs are finite, simple, undirected. For G = (V, E):

* **F(G)** — number of spanning forests of G: subsets E′ ⊆ E such that (V, E′) is acyclic,
  with all vertices retained. (This is the notation of arXiv:2611.18076.)
* **τ(G)** — number of spanning trees of G (logarithm of the complexity of G).
* **L(G)** — Laplacian matrix D − A. Eigenvalues 0 = μ₁ ≤ μ₂ ≤ … ≤ μ_n.
* **μ(G)** (or just μ) — algebraic connectivity, the second-smallest Laplacian eigenvalue.
* **K(n₁,…,n_t)** — complete multipartite graph: parts V_i of sizes n_i, all edges between
  distinct parts, none inside parts. Order n = Σ n_i. K(s^t): t parts of equal size s.
* **r** — regular degree; in this work r = s(t−1) for K(s^t).
* **Cayley formulas (used, with citations in `paper/references.bib`):**
  * Cayley (1889): labeled trees on N vertices: N^{N−2}.
  * Bipartite Cayley: trees on specified sets of sizes a, b in K_{a,b}: a^{b−1} b^{a−1}.
  * Complete multipartite Cayley: trees in K(c₁,…,c_t), N = Σ c_i, with t′ nonempty parts:
      a(c) = N^{t′−2} · ∏_{i : c_i > 0} (N − c_i)^{c_i − 1}.
    Validated numerically (t ≤ 4, c_i ≤ 4) against the matrix-tree theorem; cited as
    classical (Moon 1970; Kelmans–Chelnokov 1974). See `proofs/lemmas.md` Lemma L2.
* **Bounds under comparison** (notation of this research):
  * U_d(G) := ∏_{i≥2} (d_i + 1 − 2h_i) (Wu–Lu–Dong, Thm. 1.4) with k_i = (d_i − i + 1)₊,
    h_i = Σ_{j=i+1}^{i+k_i} 1/(d_j + 1), degrees nonincreasing.
  * U_μ(G) := τ(G) · ((1 + μ(G)⁻¹)^n − μ(G)^{−n}) (their Thm. 1.6).
* **EGF** — exponential generating function; for labeled classes, sets of trees have EGF
  exp(T(x)). Used in Theorem 3 (enumeration formulas).

Conventions for claims: every claim states its exact status (proved / verified exactly /
verified numerically / conjecture / heuristic). No claim is promoted silently.
