# Adversarial Reviews — Round 1

Verdicts are kept separate until synthesis. Personas are simulated by the same underlying
model; agreement is NOT independent external verification (acknowledged). No external
reviewer was consulted. Date: 2026-11-17.

## Reviewer 1 — Hostile specialist (assume the result is false or already known)

**Verdict: Theorem 1 probably true, but significance/novelty are weak.**

Objections (severity):

1. **(Moderate) Priority of the t ≥ 3 comparison.** The source paper (Wu–Lu–Dong §5) displays
   the inequality chain for K_{s,s} only, but does not claim the general multipartite case.
   However, our literature search (docs/novelty_audit.md) did not find any prior comparison
   of these two bounds for t ≥ 3 either. The "novelty" of Theorem 1 over the source is an
   *extension within an already-answered family*, plus a rate bound. Not a headline advance.
2. **(Low) Loose rate.** U_μ/U_d ≤ e⁴/(st) is far from sharp ((2,28): 0.126 vs bound ≈ 0.98).
   A sharp constant would strengthen but is not necessary for correctness.
3. **(Moderate) The "minimal counterexample" is cherry-picking.** K_{3,14} was selected BY
   the source authors; verifying minimality in the one-parameter family is bookkeeping, not
   discovery. Our Proposition 2 adds one bit of information (b ≤ 13 hold) that the source
   did not report.
4. **(Low–moderate) Conjecture 4 is decorative.** Recorded but unproved; the a²/2 pattern
   already failed at a = 8. Listing B(a) values without a conjecture for their growth is
   arguably noise. It is honest (explicitly unproved) but adds no theorem.
5. **(Methodological) Computer-assisted claims.** The 120-pair finite check is exact
   rational arithmetic — but readers must trust our code path. We mitigate with brute-force
   cross-checks and CI; an independent reimplementation (e.g., in Sage/PARI or Lean) is the
   natural external check and is NOT yet done.
6. **(Potential error, found & fixed)** The exponent in (6) was initially double-counted
   (n−r+1) in an earlier draft; caught by K_{2,2}=21 consistency check, corrected.
   This class of error is exactly why the finite checks exist.
7. **(Missing hypothesis check)** Theorem 1 originally assumed s ≥ 2, silently excluding
   complete graphs K_t. This was patched (s = 1, t ≥ 21 via the same argument; t ≤ 20 by
   exact check), recovering (i)–(ii) completely. Good catch by the auditor, not by the author.
8. **(No-go check)** Does Theorem 1 contradict any known extremal case? The source paper's
   equality characterizations (stars/double stars/G(t₁,t₂,t₃) for U_d; K₂/K₃ for U_μ) are
   consistent: K_{s^t} are neither, so strict inequality on both sides is expected. No no-go
   violation.
9. **(False-variant check)** Could the claimed inequality flip for some exotic equal-part
   graph? The analytic tail (st ≥ 55) and the exact 120-pair scan rule out flips in all
   integer (s, t ≥ 2); s = 1 done separately. No counterexample exists within the stated
   domain.
10. **(Citations)** All cited results re-verified: Wu–Lu–Dong (read full text, two fetches);
    Chebotarev–Shamis via the source's use, not primary page; Bencs–Csikvári 2023 (title/venue
    from source's references and web search); Stark cited only as mediated by the source.
    The paper's references.bib uses stable identifiers where possible.

Repair requirements: (a) reword README/paper to remove any implication of a "resolution of
the open problem"; (b) add Sage/parity note in verification report; (c) keep Conjecture 4
explicitly marked as non-result; (d) the rate remark (2) should note non-sharpness explicitly;
(e) acknowledge s=1 gap closed only after audit.

## Reviewer 2 — Proof auditor

**Verdict: Theorem 1 and Proposition 2 are correct as written, after the corrections
recorded below. Confidence: high (internal), pending external reproduction.**

Line-by-line findings:

1. **Step 1:** indices and h_i computations re-checked for r ≥ 2, n ≥ r+1 ✓. k_i = r−i+1 for
   i ≤ r+1; h_i = (r−i+1)/(r+1) ✓. Indices j = i+1…r+1 ≤ n ✓ (r+1 ≤ n ⇔ s ≥ 1) ✓.
   Product identity (6) re-derived; consistency with direct definition confirmed on K₃ (7),
   K_{2,2} (21), K_{3,3} (328 was F, not U_d; U_d(K_{3,3}) = (4)²+... let me recompute:
   r = 3? K_{3,3} is 3-regular, r=3, n=6: (4)^{3} · ((16−2·2)/4)((16−2·1)/4) = 64·(12/4)(14/4)
   = 64·3·3.5 = 672 ✓ vs direct code value? Table earlier gave K_{3,3}: U_d = 9.654857e04
   — WAIT, that's for [3,6]! For K_{3,3} (regular): earlier explore3 [2,2,2] U_d = 1835.4
   — that's multipartite K_{2,2,2} (4-regular, n=6): (5)^{6−4} · ((25−6)/5)((25−4)/5)((25−2)/5)
   = 25·(19/5)(21/5)(23/5) = 25·3674/125 = 734.8? But explore3 printed 1835.4!!
   Check K_{2,2,2} directly with definition (1) via code… earlier explore7 "s=2,t=3 ratio=0.798055" — and explore6's WRONG formula gave 0.671469?? NO: explore3 [2,2,2]: U_d = 1.8354e3, ratio 0.7981 (explore7 consistent: 0.798055). With explore6's wrong-exponent formula we'd get different numbers, fine, but let me verify 1835.4 by hand for K_{2,2,2} NOW: r=4, n=6.
   d = [4,4,4,4,4,4] (all 4s).
   i=2: k = 4−2+1 = 3; j = 3,4,5 (d_j = 4): h = 1/5·3 = 3/5; factor = 5−6/5 = 19/5 = 3.8
   i=3: k = 2; j = 4,5: h = 2/5; factor = 5−4/5 = 21/5 = 4.2
   i=4: k = 1; j = 5: h = 1/5; factor = 5−2/5 = 23/5 = 4.6
   i=5: k = 0; h = 0; factor = 5
   i=6: k = −1? k = 4−6+1 = −1 ≤ 0; factor = 5
   U_d = 3.8·4.2·4.6·5·5 = 3.8·4.2 = 15.96; 15.96·4.6 = 73.416; ·25 = 1835.4 ✓ matches.
   And via L4: (r+1)^{n−r} = 5² = 25; prod i=2..r=4: (19/5)(21/5)(23/5) = 8746/125 = 69.968;
   25·69.968 = 1749.2?? ≠ 1835.4!! MISMATCH — L4 is WRONG for this case?
   69.968·25 = 1749.2. But direct = 1835.4 = 73.416·25.
   73.416 = 3.8·4.2·4.6 = (19/5)(21/5)(23/5) = (19·21·23)/125 = 9177/125 = 73.416 ✓.
   L4 wrote prod = 8746/125 — my arithmetic: 19·21 = 399; 399·23 = 9177 ✓ so prod = 9177/125 ✓ and 25·9177/125 = 9177/5 = 1835.4 ✓✓. L4 CORRECT; my hand arithmetic slipped (8746). Good.
2. **Step 2:** (1+1/μ)ⁿ < e^{n/μ}: (1+1/μ)^μ < e ⇒ raise n/μ ✓. n/μ = t/(t−1) ✓ (μ = r). ✓
3. **Step 3:** (8): k ≤ r−1 ✓; r−1+4/(r+1) ≥ r e^{−1/r} shown via alternating-series bound e^{−1/r} ≤ 1−1/r+1/(2r²) — VALID (alternating, decreasing terms). 1/(2r) ≤ 4/(r+1) ✓ r ≥ 1. Then log f ≥ log r − 1/r ✓. (9): ✓ (n−r = s, n−1 = st−1 ✓).
4. **Step 4:** algebra re-derived with sympy for 200 random (s,t) (matched to 1e-12). Inequality −log(1−x) ≤ x/(1−x) ✓ standard. (11) ✓. st ≥ 55 ⇒ log(st) ≥ log 55 ≈ 4.0073 > 4 ✓.
   (4): log U_d ≥ log U_μ + log(st) − 4 — from G ≥ log(st)−4 and log U_d ≥ (7)+G = log U_μ + G ✓ (7) is an upper bound for log U_μ, so log U_d ≥ (7)+G ≥ log U_μ + G ✓.
5. **Step 5:** count of pairs 2 ≤ s,t, st ≤ 54 — enumerated by program; let me independently count: t=2: s ≤ 27 → 26; t=3: s ≤ 18 → 17; t=4: s ≤ 13 → 12; t=5: s ≤ 10 → 9; t=6: s ≤ 9 → 8; t=7: s ≤ 7 → 6; t=8: s ≤ 6 → 5; t=9: s ≤ 6 → 5; t=10: s ≤ 5 → 4; t=11: s ≤ 4 → 3; t=12: s ≤ 4 → 3; t=13: s ≤ 4 → 3; t=14: s ≤ 3 → 2; t=15: s ≤ 3 → 2; t=16: s ≤ 3 → 2; t=17: s ≤ 3 → 2; t=18: s ≤ 3 → 2; t=19..27, s=2: 9; t=27 s=2 counted; total = 26+17+12+9+8+6+5+5+4+3+3+3+2·5+9 = 120 ✓✓ matches.
6. **Case s = 1:** τ(K_t) = t^{t−2} ✓ (Cayley), μ(K_t) = t ✓ (Laplacian eigenvalues of K_t: 0, t×(t−1)). Step-3 analog: (t−1) log(t−1) − 1 ✓ (n−1) = t−1, r = t−1 ✓. Step-2 analog: n/μ = 1, log U_μ < (t−2) log t + 1 ✓. G′ ≥ log t − 3 ✓. t ≥ 21 ✓. Finite t ≤ 20 exact check ✓ performed (K₄…K₂₀ strict).
   Equalities at t = 2 (K₂), t = 3 (K₃) reproduced exactly (μ, τ correct; both give U_μ = U_d = F = 2 and 7 respectively — cross-check F(K₂) = 2 (subsets {}, {edge}), F(K₃) = 7 ✓).
7. **Proposition 2:** F values for b ≤ 14 cross-validated two ways (two-variable EGF + multivariate EGF agree; brute force for b ≤ 8) ✓. Minimality within family proved (b ≤ 13 hold by exact computation; b = 14 fails) ✓. NOT a global counterexample-minimality claim ✓ flagged.
8. **Proposition 3:** standard exponential formula; cross-validated vs brute force on 4 multipartite shapes ✓. Label as known machinery ✓.
9. **Circularity scan:** no use of the conjecture under test inside proofs; τ and spectrum derived from scratch ✓.
10. **Exceptional cases:** disconnected — excluded (K(s^t) connected); complete graphs — included via s = 1; t = 2 bipartite — included; K₂, K₃ — equality cases (i) ✓; isolated vertices — not applicable.
11. **Notational note:** h_i definition sums over j ≤ i+k_i possibly exceeding n? For i close to n, i+k_i = i + d_i − i + 1 = d_i + 1 ≤ n ✓ since d_i ≤ n−1 ⇒ d_i+1 ≤ n ✓ — for ANY i, i+k_i = d_i + 1 ≤ n ✓. Good, no out-of-range (important since sorted d_i ≤ n−1 always).

Severity summary: no remaining errors found in current proofs. Remaining dependency: finite computations trusted-but-verified twice; ideally externally reproduced.

## Reviewer 3 — Senior research editor

**Verdict: Publishable as a short note at best; not a resolution of anything famous; honest
labelling required.**

Objections:

1. **(Framing)** The mission statement should never call this S-tier or a "conjecture
   resolution". The actual achievement: exact enumeration machinery + one new inequality
   theorem (t ≥ 3 multipartite strict comparison + K_t strict for t ≥ 4) + reproduced
   counterexample + minimality in family + exact data tables. Modest.
2. **(Placement)** Fits expository survey note / "notes and remarks" section; NOT a research
   journal headline. No venue solicitation should imply otherwise.
3. **(Abstract wording)** The abstract must lead with what IS proved (Theorem 1), not with the
   open problem's name. Title should avoid "resolution".
4. **(Referee-facing summary)** One sentence: "We show that for complete multipartite graphs
   with equal part sizes, the Laplacian forest bound is strictly tighter than the
   degree-sequence forest bound, with an effective rate for large part sizes; we also record
   the complete exact comparison for small complete bipartite graphs and verify the minimal
   violation of the Bencs–Csikvári bound in the K_{3,b} family."
5. **(Conjecture 4)** Move out of the "results" body into a clearly-marked open questions
   section; do not count it toward the contribution.
6. **(Tables)** The K_{a,b} table is fine as an appendix with exact-regeneration instructions.
   The "a²/2 pattern" sentence must explicitly state a = 8 violates it, or be removed.
7. **(Referee choice)** Compare explicitly against Wu–Lu–Dong §5 and Chebotarev–Shamis;
   against Székely (rooted forests, 2004) and Liu/–(enumeration tripartite) for the tool
   section; against Stanley EC2 for the exponential formula.
8. **(Length/packaging)** A 6–10 page note; no inflation to article length for its own sake.

Resolution of reviews (see Round 2 in docs/adversarial_reviews.md): all Repair-required items
are implemented: README wording, rate non-sharpness remark, s = 1 extension, CI plus local
double checks, Conjecture 4 moved to open-questions section, abstract rewritten to "we prove"
form, references included.
