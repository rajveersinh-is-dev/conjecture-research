# Candidate Problem Portfolio and Selection Record

Research agent: autonomous system operating as one coordinated research program.
Session date: 2026-11-16 … 2026-11-17.

## Method

1. Swept new arXiv listings (math.CO, math.NT, 2026-11-16) and current open-problem
   sources (Open Problem Garden, Palomar registry, recent refutation literature).
2. Shortlisted conjectures/open problems with elementary statements and clear novelty
   prospects; eliminated every candidate that (i) had already been resolved in the
   same days/weeks (checked status), (ii) required resolving a known famous open
   problem to proceed, or (iii) could not be settled with the available tools and time.
3. All remaining candidates were scored with the agreed framework
   (significance 25%, originality 20%, plausibility of attack 20%, conceptual advance 15%,
   clarity 10%, community relevance 10%).

## Candidates considered (status verified 2026-11-16/17)

| # | Problem | Status (verified) | Disposition |
|---|---------|-------------------|-------------|
| A | TxGraffiti zero-forcing conjecture Z(G) ≤ α(G)+1 (cubic G ≠ K₄) | REFUTED 2026-07 (arXiv:2607.23664, Fischer; 24-vertex max-degree-3 counterexample, α=9, Z=11) | Eliminated — resolved |
| B | Bencs–Csikvári spanning-forest bound F(G) ≤ ∏ dᵢ for δ ≥ 3 | REFUTED 2026-11 (arXiv:2611.18076, Wu–Lu–Dong); independent exact verification here (K₃,₁₄ violates: F = 13 186 891 776 > 14³·3¹⁴ = 13 124 466 936) | Eliminated as a conjecture; see #J |
| C | Payne's conjecture (regular antipodal planes only for s=2,3); Adriaensen–Bamberg–Williford 2026 proved nonexistence 4 ≤ s ≤ 14 | Extension to s = 15 requires a 2-(121,16,2) biplane, whose existence is an explicit OPEN design problem (Crnković 2020) | Eliminated — would require solving a famous open problem in passing |
| D | Brouwer toughness bound equality classification (Gu 2021, t ≥ d/λ−1) | Open, but equality cases run through strongly regular graphs; no elementary route available in this session | Deferred — unscored, high risk |
| E | Haemers Laplacian toughness bound equality characterization | RESOLVED 2026-11 (arXiv:2611.18193, Li–Ku) | Eliminated — resolved |
| F | Bencs–Csikvári conjecture restricted to r-regular graphs | Already PROVED for r ≥ 2 (Wu–Lu–Dong, Thm 1.2, via Bencs–Csikvári) | Eliminated — not open |
| G | Chandrakar–Singh conjecture, perfect matching complexes of grid graphs (3×2n proved 2026) | Next case (4×2n) requires a new discrete-Morse argument of unclear feasibility | Deferred — high risk, unclear payoff |
| H | Polynomial upper bound for dimension of higher Bruhat orders (arXiv:2611.17465) | Open; deep geometric/poset machinery | Eliminated — speculative, high risk |
| I | Complete the degree-spectrum determination of Borwein multiples of L³ | Missing degrees 151–214 need exhaustive subset-sum search at 2⁵⁰⁰ scale | Eliminated — not feasible |
| J | **Wu–Lu–Dong §5 open problem: "a complete characterization of graph classes in terms of the relative sizes of these two upper bounds remains an open problem"** (bounds: (i) F(G) ≤ ∏(dᵢ+1−2hᵢ); (ii) F(G) ≤ τ(G)((1+μ⁻¹)ⁿ−μ⁻ⁿ)) | **OPEN as stated; a precise, verifiable sub-problem is tractable** | **SELECTED (partial attack, documented below)** |
| K | Borbényi–Csikvári–Luo bound equality refinements | Resolved in Wu–Lu–Dong | Eliminated |
| L | Smallest counterexample to Bencs–Csikvári across all δ ≥ 3 graphs | Feasibility requires enumeration of all graphs to n ≈ 17 with #P-hard F(G) evaluation per graph; not tractable exactly in session | Eliminated |

## Scores for the selected problem (J)

| Criterion | Weight | Score (0–10) | Rationale |
|---|---:|---:|---|
| Mathematical significance | 25% | 4 | A direct response to a problem posed in a 2026 arXiv paper; improves understanding of spanning-forest bounds; NOT a major conjecture |
| Genuine potential for original contribution | 20% | 5 | No prior treatment of complete multipartite K(s^t), t ≥ 3, in the source; new inequalities provable |
| Plausibility of rigorous attack route | 20% | 8 | Closed-form Laplacian spectrum/τ; elementary bounds; finite exact verification feasible |
| Opportunity for conceptual advance | 15% | 3 | Technical comparison, not a new framework |
| Clarity & verifiability | 10% | 9 | Fully checkable; exact rational computation + short proof |
| Community relevance | 10% | 4 | Small but active community (spectral graph theory / enumeration) |
| **Weighted total** | | **5.0 / 10** | Below S-tier; honest "research note" tier |

## Why (J) was selected

Every higher-significance elementary target was eliminated by verification of current status
or by infeasibility. (J) is the only surviving candidate that is (a) explicitly open,
(b) elementary, (c) amenable to a complete, checkable treatment, and (d) not already
addressed by someone else. The decision maximizes the probability of a *correct, novel,
verifiable* contribution rather than the probability of a headline result, which is the
honest optimum under the mission's constraints.

## Scope accepted (not overreaching)

* Complete solution of the open problem as stated is NOT claimed.
* The delivered mathematical content:
  1. Exact enumeration formulas for F on complete multipartite graphs (EGF + bipartite formula).
  2. **Theorem 1 (proved):** U_μ(K(s^t)) < U_d(K(s^t)) for all integers s ≥ 2, t ≥ 2 —
     strictly; with a quantitative rate U_μ/U_d ≤ e⁴/(st) for st ≥ 55.
     This resolves the comparison for the *regular multipartite family*, subsuming the
     K_{s,s} display of Wu–Lu–Dong as the t = 2 case.
  3. **Conjecture 1 (not proved):** exact comparison table for ALL complete
     bipartite K_{a,b}, 1 ≤ a ≤ b ≤ 12 (K_{5,12} → U_μ smaller), and flip thresholds for
     a ≤ 8 up to b ≤ 33 (transition from U_μ-smaller to U_d-smaller); the flip threshold
     is NOT given a closed form (a = 8 violates the apparent a²/2 pattern).
  4. **Counterexample refinement:** independent exact verification of the K₃,₁₄
     counterexample; minimality of K₃,₁₄ *within the K₃,b family* (not global).
  5. **Conjecture (labeled, unproved):** for each fixed a ≥ 3, the comparison sign flips
     at a finite b = B(a); B(a) ≈ a²/2 for even a ≤ 6 within computed range.
* The complete-bipartite irregularity (non-monotone transition) is documented with exact
  data; no general characterization is claimed.
