# Problem Dossier: The Two Independent Upper Bounds for Spanning Forests

Task class: partial attack on an explicit open problem. Research status: IN PROGRESS
(see `docs/research_log.md`). Last updated: 2026-11-17.

## 1. The open problem (source)

Wu, S., Lu, S., Dong, X., "Upper bounds for the number of spanning forests of a graph",
arXiv:2611.18076v1, 13 Nov 2026. Section 5, "Further discussion":

> "The above discussion shows that neither upper bound is uniformly tighter than the
> other. Consequently, a complete characterization of graph classes in terms of the
> relative sizes of these two upper bounds remains an open problem."

The two upper bounds for F(G) = |{acyclic E′ ⊆ E(G)}| (non-isolated-free F counts spanning
forests with all vertices retained; notation follows the source):

* **Degree-sequence bound (their Thm 1.4):** F(G) ≤ ∏_{i≥2} (d_i + 1 − 2h_i), where d_i are
  the degrees in nonincreasing order, k_i = (d_i − i + 1)₊, h_i = Σ_{j=i+1}^{i+k_i} 1/(d_j + 1).
  We denote the RHS by **U_d(G)**. Equality iff G is edgeless, a star, a double star,
  a graph G(t₁,t₂,t₃), or these with isolated vertices (their characterization).
* **Laplacian bound (Chebotarev–Shamis [7] used by Wu–Lu–Dong, Thm 1.6):**
  F(G) ≤ τ(G)·((1 + μ⁻¹)ⁿ − μ⁻ⁿ), where τ(G) is the number of spanning trees, μ the
  algebraic connectivity (second-smallest Laplacian eigenvalue), n = |V(G)|.
  We denote the RHS by **U_μ(G)**. Equality iff G ≅ K₂ or G ≅ K₃ (their Thm 1.6).
* For comparison, the sharper general bound of Borbényi–Csikvári–Luo (their Thm 1.1):
  F(G) ≤ ∏ (d_i + 1); and for r-regular graphs r ≥ 2: F(G) ≤ rⁿ (Bencs–Csikvári 2023,
  their Thm 1.2). Their headline Thm 1.3: δ(G) ≥ n/3 (n ≥ 7) implies F(G) < ∏ d_i.
* The Bencs–Csikvári conjecture F(G) ≤ ∏ d_i for δ ≥ 3 was DISPROVED by them via
  F(K_{3,14}) > 14³·3¹⁴ (verified here independently).

## 2. What is known about the comparison (source + this work)

From the source paper §5:
* Stars, double stars, G(t₁,t₂,t₃): U_d(G) = F(G) < U_μ(G) (equality in Thm 1.4).
* K_{s,s} (s ≥ 2): U_μ(K_{s,s}) ≤ (s+1)^{2s}/s² < (s+1)^{2s−3}(3s+1) ≤ U_d(K_{s,s});
  i.e., U_μ is strictly tighter on K_{s,s} (their §5 inequality).

From this work (see `experiments/`):
* Complete multipartite K(s^t), t ≥ 3: U_μ < U_d with a quantitative gap (this is
  **Theorem 1** — proved, see `proofs/theorem_1.md`).
* Complete bipartite K_{a,b}, 1 ≤ a ≤ b ≤ 12: full exact sign determination; U_μ smaller
  near the diagonal; transition to U_d smaller off-diagonal (table; flip at b = 5 for a = 3,
  b = 8 for a = 4, …, b = 25 for a = 7, b = 33 for a = 8). The apparent pattern b_flip ≈ a²/2
  breaks at a = 8. Exact data only; no closed form claimed.
* For fixed a ≥ 3, the ratio U_μ/U_d grows monotonically in b beyond the flip (checked for
  3 ≤ a ≤ 8, b up to 33); the authors' own asymptotic ((1+1/a)^b / b^a → ∞) shows the
  Bencs–Csikvári violation persists; whether U_d/U_μ → ∞ for fixed a is open (conjecture
  recorded, not asserted).

## 3. The precise gap addressed

The source leaves completely open which graphs satisfy U_μ < U_d vs U_d ≤ U_μ. A complete
characterization is out of reach in this session. We close a tractable piece of it:
* a clean theorem for the whole equal-part multipartite family (Theorem 1, all s ≥ 2, t ≥ 2),
* a quantitative rate,
* the complete exact comparison across K_{a,b} for small parameters (verification),
* and a proof-level treatment of the counterexample K₃,₁₄ with minimality in its family.

## 4. Why this is meaningful (and limits of significance)

* Satisfies the standing request of the source paper, at least for the most symmetric family.
* Yields exact data useful for future characterizations (e.g., the "diagonal band" structure).
* Provides a reusable exact enumeration framework (two independent implementations,
  cross-validated) for spanning forests of complete multipartite graphs.
* Significance is deliberately NOT inflated: this is a research note-scale result, and is
  labeled as such throughout (see `docs/adversarial_reviews.md` and README).

## 5. Definitions and standing hypotheses

* Graphs are finite, simple, undirected. Connected multipartite complete graphs are
  considered; isolated vertices are handled by the source conventions where needed.
* F(G) counts ALL acyclic subsets of E(G) (all vertices kept).
* τ(G): number of spanning trees; μ(G): algebraic connectivity (second-smallest Laplacian
  eigenvalue); for regular graphs μ = degree − second-largest adjacency eigenvalue.
* K(n₁,…,n_t): complete multipartite graph with parts of sizes n₁,…,n_t. K(s^t) = t parts of
  size s.
* All exact arithmetic uses rational numbers; computer-verified claims are labeled and
  reproduce via `experiments/`.

## 6. Sources (verified, primary)

1. Wu, S., Lu, S., Dong, X., *Upper bounds for the number of spanning forests of a graph*,
   arXiv:2611.18076v1 (13 Nov 2026). (accessed 2026-11-16)
2. Bencs, F., Csikvári, P., *Upper bound for the number of spanning forests of regular
   graphs*, European J. Combin. 110 (2023), 103677.
3. Borbényi, M., Csikvári, P., Luo, H., *On the number of forests and connected spanning
   subgraphs*, Graphs Combin. 37 (2021), 2655–2678.
4. Chebotarev, P., Shamis, E. V., *The matrix-forest theorem and measuring relations in
   small social groups*, Autom. Remote Control 58 (1997), 1505–1514.
5. Stark, D., / bipartite forest asymptotics (as cited by the source as [16]).
6. (For equality-context only) Li, Y., Ku, C. Y., *Graphs attaining Haemers' toughness
   bound*, arXiv:2611.18193v1 (13 Nov 2026).

Full bibliographic details with DOIs/links: `paper/references.bib`.

## 7. Explicit non-goals / out of scope

* No complete characterization of the sign of U_μ − U_d over all graphs (not achievable now).
* No improvement of the source theorems themselves.
* No claim that K₃,₁₄ is the minimal counterexample among ALL graphs with δ ≥ 3 — only
  within the family K_{3,b} (b minimal such that F(K₃,b) > ∏ d_i).
* No claim regarding S-tier or "resolved conjecture" status anywhere.
