# Literature Review (targeted)

Scope: only literature required to (a) determine the status of the two forest bounds,
(b) determine novelty of the equal-part multipartite comparison, (c) pin down the
K₃,₁₄ counterexample and its provenance. Accessed 2026-11-16/17 via web search/fetch;
primary sources (arXiv) preferred. Not a systematic review.

## 1. The two bounds (source of the open problem)

**Wu, Lu, Dong. Upper bounds for the number of spanning forests of a graph.
arXiv:2611.18076v1 [math.CO], 13 Nov 2026.** (read in full, twice; HTML version; license CC BY 4.0)
Establishes:
* Thm 1.1 (Borbényi–Csikvári–Luo): F(G) ≤ ∏(dᵢ+1).
* Thm 1.2 (Bencs–Csikvári 2023): r-regular ⇒ F(G) ≤ rⁿ.
* Conjecture 1.1 (disproved): δ ≥ 3 ⇒ F(G) ≤ ∏ dᵢ. Counterexample K_{3,14}: F = 13 186 891 776 > 13 124 466 936.
* Thm 1.3: δ ≥ n/3 (n ≥ 7) ⇒ F(G) < ∏ dᵢ.
* Thm 1.4: F(G) ≤ U_d(G) := ∏_{i≥2}(dᵢ+1−2h_i); equality iff edgeless/star/double star/G(t₁,t₂,t₃) or +isolates.
* Thm 1.5 (Chebotarev–Shamis): F(G) ≤ det(I+L) = ∏(1+λᵢ).
* Thm 1.6: F(G) ≤ U_μ(G) := τ(G)((1+μ⁻¹)ⁿ − μ⁻ⁿ); equality iff K₂ or K₃.
* §5 Further discussion (the open problem): stars vs K_{s,s} example;
  "neither upper bound is uniformly tighter … a complete characterization of graph classes
  in terms of the relative sizes of these two upper bounds remains an open problem."
Their §5 also contains the inequality chain for K_{s,s}: U_μ < U_d for s ≥ 2.

## 2. Preceding forest/bounds literature

* **Bencs, Csikvári 2023 (EJC 110, 103677):** F(G) ≤ rⁿ for r ≥ 2 regular graphs.
* **Bencs, Csikvári 2022 (JCTB 157, 500–523):** evaluations of Tutte polynomials of regular graphs (F = T(2,1) connection).
* **Borbényi, Csikvári, Luo 2021 (Graphs & Combin. 37, 2655–2678):** F(G) ≤ ∏(dᵢ+1).
* **Chebotarev, Shamis 1997 (Autom. Remote Control 58, 1505–1514):** matrix-forest theorem; weighted forests and determinants of L + diag(w).
* **Stark:** as cited by the source for exact F(K_{m,n}) enumeration — the source uses it for the K_{3,14} value; we used the EGF independently and reproduce the value.
* **Kelmans–Chelnokov 1974 (JCTB 16, 197–214):** polynomial identity framework for tree counts (as cited by the source); used background for complete multipartite tree formula (L2). Their formulas underlie standard forest enumeration.
* **Moon 1970:** survey of proofs of Cayley's formula (background only).
* **Jaeger–Vertigan–Welsh 1990 (Math. Proc. Cambridge Philos. Soc. 108, 35–53):** #P-hardness of F(G).

## 3. Enumeration of forests in multipartite complete graphs (tool context)

* **Sung Sik, U. (2013), arXiv:1311.0706v2:** total (rooted) forests of labeled complete tripartite graphs — count formula via combinatorial decomposition.
* **Székely 2004 (Ars Combin. 73, 97–100):** counting rooted spanning forests of complete multipartite graphs (rooted count Δ(m;p;k) formulas).
* **Jin & Liu (per Székely citation chain, and per DMTCS article 1248):** formula for h-edge spanning forests of complete bipartite graphs; simple formula for rooted spanning forests.
None of these addresses the bounds' comparison problem; the tool overlap is the standard exponential formula (Stanley EC2 §5.2).

## 4. Equality-case context (recently resolved, not our problem)

* **Li, Ku (2026-11-13), arXiv:2611.18193v1:** characterization of Haemers' Laplacian
  toughness equality (regular complete multipartite graphs are exactly the regular equality
  graphs; complement has a complete component of order ≥ every other component's spectral
  radius). Independent use: sanity check that no theorem here contradicts it (different
  problem). We did not use their theorem.
* **Gu (2021, SIAM J. Discrete Math. 35(2), 948–952):** Brouwer's conjecture t ≥ d/λ − 1.
  Equality classification open in general (K_{m×r} analyzed; our files document the
  exploration and the decision NOT to attack it this session).

## 5. Competing program (FAR) and other 2026-11 arXiv items (checked)

New-submission scan (2026-11-16) noted, inter alia:
* arXiv:2611.18076 (source, Section 4),
* arXiv:2611.18193 (Haemers equality, resolved),
* arXiv:2607.23664 (TxGraffiti Z-conjecture refuted),
* arXiv:2608.16977 (FAR pilot with author-reviewed resolutions, incl. a resolved
  problem previously shown open),
* arXiv:2611.17584 (Ulam sequence subexponential bound).
None of these covers the §5 comparison open problem. The 2026-11 blow-up of activity makes
oversight of a concurrent note possible; `docs/novelty_audit.md` records this residual risk.

## 6. Conclusion of the review

The §5 open problem is formally open in every source we could find; no prior equal-part
multipartite comparison exists in the consulted literature. Confidence: moderate-high,
not absolute; subject to the residual-risk disclaimer in `docs/novelty_audit.md`.
