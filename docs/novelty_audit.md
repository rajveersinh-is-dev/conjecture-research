# Novelty Audit

Accessed: 2026-11-16/17. Scope: spanning forests bounds, enumeration of forests of complete
multipartite graphs, the Wu–Lu–Dong §5 open problem, and the K₃,₁₄ counterexample.

## Searches performed

| Query | Engine | Result (key items) |
|---|---|---|
| spanning forests complete multipartite enumeration formula | web search | arXiv:1311.0706 (Liu et al., total forests tripartite); Székely (rooted forests, Ars Combin. 73); Jin & Liu (h-edge forests bipartite) |
| "Upper bounds for the number of spanning forests" (source) | web search | Source paper itself (arXiv:2611.18076); no independent literature |
| Bencs–Csikvári spanning forest conjecture counterexample | web search | Resolves to the source paper only (Nov 2026) |
| relative sizes of the two forest bounds characterization | web search | No hits; open problem exists only in the source paper (as of 2026-11-17) |
| K_{3,14} spanning forests 13186891776 | web search | No hits (a fresh evaluation) |
| Cayley complete multipartite spanning trees formula | web search | Standard (Kelmans–Chelnokov 1974; Moon 1970) |
| "F(G) ≤ ∏(dᵢ+1)" Borbényi bound equality | web search | Resolved in source paper |
| Haemers toughness equality classification | web search | RESOLVED 2026-11 (Li–Ku arXiv:2611.18193) — equality context only |
| TxGraffiti zero forcing conjecture | web search | REFUTED 2026-07 (arXiv:2607.23664) |

## Novelty comparison table

| Prior result | What it establishes | What it does NOT establish | This work |
|---|---|---|---|
| Wu–Lu–Dong Thm 1.4 (source) | F(G) ≤ U_d(G); equality = stars/double stars/G(t₁,t₂,t₃) | Tightness vs any other bound; nothing on multipartite families | Strict comparison proved for equal-part K(s^t) (our Thm 1) |
| Wu–Lu–Dong Thm 1.6 (Chebotarev–Shamis based) | F(G) ≤ U_μ(G); equality iff K₂, K₃ | Any comparison | Same; K₂ = K₃ equality reproduced |
| Wu–Lu–Dong §5 | Stars: U_d < U_μ; K_{s,s}: U_μ < U_d displayed | t ≥ 3 multipartite; complete graphs K_t, t ≥ 4 (our (i),(ii)) | Strict inequality for K(s^t), all s ≥ 1, t ≥ 2 |
| Wu–Lu–Dong §1 | Counterexample K₃,₁₄ violates Bencs–Csikvári | Minimality of 14 in family; b ≤ 13 hold (our Prop 2) | Proposition 2 (verification) |
| (no source found) | Prior treatment of the two bounds' relative sizes on complete multipartite K(s^t) | — | None found in searched sources |
| Székely 2004 / Liu et al. 2013 | Rooted and tripartite forest enumeration formulas | The bounds' comparison; the K_{a,b} exact table | Citations credited; not our tools' novelty |
| Bencs–Csikvári 2023 | F(G) ≤ rⁿ for r-regular (r ≥ 2) | Comparison with U_d/U_μ forms | Not used (boundary case different) |
| Stanley EC2 §5.2 | Exponential formula | This application | Tool only |

## What is claimed novel (with caution)

1. **Theorem 1** (strict comparison + rate) on equal-part multipartite graphs, t ≥ 3 (the
   t = 2 equal-bipartite case was displayed in the source by an inequality chain; our proof
   is independent and covers t ≥ 3 and K_t, t ≥ 4). The t ≥ 3 statement, the s = 1 extension,
   and the rate bound were not found in any searched source; novelty claims are conditional
   on the search above and remain subject to external review.
2. **Proposition 2** (family-local minimality; exact for b ≤ 14) — small, verifiable, new as
   far as the search showed.
3. **Exact K_{a,b} comparison tables and flip thresholds** a ≤ 8, b ≤ 33 — data, no theorem.
4. The **complete enumeration framework** (EGF machinery + cross-validated implementation) is
   a supporting artifact, not a headline novelty.

## What is NOT claimed

* A resolution (even partial) of the §5 open problem in full generality.
* Any new disproof or proof of the Bencs–Csikvári conjecture (it was already disproved).
* Novelty of the enumeration formulas as such (standard exponential formula).
* That our simulated reviews constitute independent verification.
* That the flip-threshold pattern has or lacks a closed form.

## Residual risk

The comparison literature is thin and recent; a 2026 arXiv paper or a journal article outside
the searched venues may contain the Theorem 1 statement. This is recorded as uncertainty U-N1
in `results/theorem_status.md` and the paper's limitations.
