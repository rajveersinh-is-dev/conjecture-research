# Theorem Status (master list, 2026-11-17)

| ID | Statement | Status | Confidence |
|---|---|---|---|
| Thm 1 | K(s^t) (s ≥ 1, t ≥ 2): K₂, K₃ equality; otherwise U_μ < U_d; s ≥ 2 ∧ st ≥ 55 ⇒ U_μ/U_d ≤ e⁴/(st) | **PROVED** (plus 120-pair exact boundary; s = 1 tail analytic) | High (internal) |
| Prop 2 | In {K_{3,b}}: bound holds b ≤ 13, fails b = 14 (minimal in family); violates at 14 ≤ b ≤ 19 (exact) | **PROVED** (exact computation) | High |
| Prop 3 | EGF enumeration formula for forests of complete multipartite graphs | **PROVED** (standard machinery; validated) | High |
| Conj 4 | ∃ least B(a) s.t. U_d < U_μ for b ≥ B(a); values 3, 5, 8, 13, 18, 25, 33 for a = 2..8 | **CONJECTURE** (verified ≤ a = 8, b ≤ 33) | — |
| Data | Complete exact K_{a,b} comparison table (a ≤ b ≤ 12) | **VERIFIED-EXACT** | High |
| Data | Flip thresholds a ≤ 8 up to b = 33 | **VERIFIED-EXACT** | High |
| (not ours) | Bencs–Csikvári conjecture δ ≥ 3 false | **REFUTED in literature** (arXiv:2611.18076); independently verified here | — |
| (not ours) | Haemers toughness equality characterization | **RESOLVED in literature** (arXiv:2611.18193) | — |
| Open | General sign characterization of U_μ − U_d over all graphs | **OPEN** (problem posed by Wu–Lu–Dong §5; not resolved here) | — |
| Open | Sharp asymptotic of U_μ/U_d for fixed t | **OPEN** | — |
| Open | U_μ vs U_d for unequal-part multipartite (e.g., K_{a,b}) | **OPEN**, irregular data only | — |
| Open | Sage/Lean/external reproduction | **NOT DONE** | — |

## S-tier scoring (honest; not an objective measure)

Criterion | Weight | Score | Evidence
---|---:|---:|---
Mathematical correctness & completeness | 30% | 7 | Theorem 1 proved except 120-pair finite verification (exact); Prop 2 exact; no known defects after Round 2; but no external check |
Novelty & differentiation from prior work | 25% | 3 | t ≥ 3 extension of a displayed t = 2 result; rate bound; tables; "literature search did not identify a prior statement" — thin novelty |
Importance of the problem | 20% | 3 | Explicitly posed sub-problem in a 2026 arXiv paper; not a famous conjecture; small community |
Conceptual depth & explanatory value | 15% | 4 | Clear inequalities chain; explains WHY multipartite graphs lean U_μ; no new framework |
Reproducibility & documentation quality | 10% | 8 | Exact arithmetic everywhere; two code paths; tests; CI; full log |
**Weighted** | | **4.0 / 10** | Verdict: **research note; not S-tier, not even "strong contribution" honestly — a solid, correct, modest technical note with a complete research record.** |

Strongest reason for shortfall: the target problem is an explicitly posed but narrow
sub-question with low significance; the main theorem is an extension of known displays
by standard techniques.

## What would be needed for more

* External reproduction by an independent party (highest value now).
* A full solution of the §5 characterization problem (open; likely needs machinery beyond
  this session).
* A sharp rate and a structural description of the K_{a,b} flip curve (open).
