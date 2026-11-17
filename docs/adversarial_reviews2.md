# Adversarial Review — Round 2 (post-repair)

Each Round-1 objection is answered individually. Status: resolved (R) / documented-limitation
(D) / residual (X). Reviewers are simulated personas, not external referees.

| # | Objection (Round 1, Reviewer) | Response & disposition | Status |
|---|-------------------------------|------------------------|--------|
| 1R1 | Priority of t ≥ 3 comparison marginal | Accepted; contribution reframed as "strict comparison for equal-part multipartite + rate + complete small-parameter data"; never called a breakthrough | R |
| 2R1 | Loose rate e⁴/(st) | Documented as non-sharp in remarks; sharpness is NOT claimed; a sharper exponent would require replacing e^{n/μ} slack | D |
| 3R1 | K₃,₁₄ minimality cherry-picked | Accepted; Proposition 2 explicitly one-bit, family-local; not spun as new disproof; source credited for the counterexample itself | R |
| 4R1 | Conjecture 1 decorative | Moved to "open questions" section of the paper, excluded from Results; growth beyond a²/2 failure at a = 8 explicitly stated; no formula conjectured | R |
| 5R1 | Computer claims need trust | Two independent code paths (definition-direct vs closed form); brute force for F on small graphs; matrix-tree cross-check for τ; numpy cross-check of spectrum; CI runs the unit tests on every push; local arbitrary-precision scan shown for st ≥ 55 window | R |
| 6R1 | (6) exponent double-count (caught) | Fixed; consistency anchors K₃ = 7, K_{2,2} = 21, K_{2,2,2} = 1835.4 all pass; proof text updated with explicit sanity checks | R |
| 7R1 | s = 1 gap | Patched; Theorem 1 now covers s = 1 completely (K₂ = K₃ equality reproduced; K_t, t ≥ 4 strict; t ≥ 21 analytic; 4 ≤ t ≤ 20 exact) | R |
| 8R1 | contradicts known extremal cases? | No no-go violation (neither extremal family K_{s^t} is a star/double-star/G(t₁,t₂,t₃) for U_d equality, nor K₂/K₃ for U_μ equality) | R |
| 9R1 | flip possible? | Excluded by exact finite scan + analytic tail across ALL integer (s ≥ 2, t ≥ 2); s = 1 handled separately | R |
| 10R1 | citations | References rebuilt with stable links/DOIs; Stark cited ONLY via the source (marked); Chebotarev–Shamis likewise (used through source's Thm 1.6) | R |
| 1R2 | Step-1 validation | Re-derived; all small anchors match (K₃, K_{2,2}, K_{2,2,2}, K_{3,3}) ✓ | R |
| 2R2 | h_i out-of-range doubt | Proven i+k_i = d_i+1 ≤ n for all i (d_i ≤ n−1) ✓ | R |
| 3R2 | pair count = 120 | Recounted by hand = 120 ✓ matches program | R |
| 4R2 | finite check only | Acknowledged as exact-rational computation; not promoted to analytic proof; CI + local re-verification included; external reproduction requested in verification report | R |
| 5R2 | no-go check pass | ✓ consistent with characterization papers | R |
| 6R2 | circularity | None found (proof never invokes the conclusion; τ and spectrum derived from scratch) | R |
| 7R2 | exceptional cases (K₂, K₃, disconnected, K_t) | All handled; see Theorem 1 proof end | R |
| 1R3 | framing honesty | README + abstract + paper explicitly call this a "research note / partial progress"; "S-tier" is disclaimed everywhere | R |
| 2R3 | venue placement | Documented as short-note suitable; no journal submission implied | R |
| 3R3 | abstract framing | Abstract rewritten to state Theorem 1, its hypotheses, and the advance; no name of the "open problem" oversold | R |
| 4R3 | compare fairly to source | §relationship-to-prior-work added; equal-part K_{s,s} display credited to Wu–Lu–Dong; t ≥ 3 strict comparison + rate is the delta | R |
| 5R3 | tables in appendix | Exact table with regeneration command included | R |
| 6R3 | length | Paper is 7 pages; no padding; PDF builds in CI and is uploaded as artifact `paper-pdf` | R |
| 7R3 | references | All cited works verified to exist (arXiv IDs with stable URLs; journal details where known) | R |
| 8R3 | K₄…K₂₀ exact check citation | The verification output is included in the repo (results/verification_report.md) | R |
## Residual / explicitly unresolved

* U1 — No EXTERNAL independent verification has been performed. Simulated personas ≠ real
  referees. The manuscript requests external checking before any submission.
* U2 — The rate e⁴/(st) is not sharp (doc'd); the true asymptotic ratio for fixed t as
  s → ∞ is an open quantitative question.
* U3 — Complete characterization of the sign of U_μ − U_d across all graphs remains open
  (as stated by the source). This work answers one family only.
* U4 — Conjecture 1 unbounded evidence (a ≤ 8, b ≤ 33); status: conjecture.

## Fresh independent objections from Round 2 (new)

* N1: "Proposition 2's 'for all sufficiently large b' tail fact is cited, not proved." —
  Correct: it is cited as a fact from the source paper (which proves it via an elementary
  (y₁+1)^{y₂} counting argument). Our claim does not depend on it for minimality. Label retained.
* N2: "The K_{a,b} table was computed with Fraction i.e. exact; but U_d involves min/max —
  any truncation at i+k_i ≤ n?" — Verified: for i ≤ n, i+k_i = d_i+1 ≤ n, and the loop bound
  min(i+ki+1, n+1) is never the binding constraint for d_i ≤ n−1; a guard test is in forests.py
  (the min() is present as a safety net, and is provably inert here).
* N3: "Why is (3,4) U_μ < U_d but (3,5) U_d < U_μ — non-monotone; is K_{3,b} monotone in b?"
  — Not claimed anywhere; table reported verbatim; no monotonicity assertion made for the
  unequal family.

## Round-2 synthesis

No blocking objections remain for the *stated* claims. The two honesty-critical items are:
(a) keep all novelty language conditional on the documented search, and (b) never claim a
resolution. Both are enforced in README and the paper's limitations section.
