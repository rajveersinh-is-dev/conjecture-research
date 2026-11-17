# Research Log (Chronological)

All entries: 2026-11-16/17 unless noted. Failed approaches preserved, not deleted.

## Phase 1 — Environment & sources (done)
* Tools available: Python 3.14.6; sympy 1.14.0; networkx 3.6.1; numpy/scipy; python-sat;
  z3-solver; PuLP; cvxpy; git 2.x; gh 2.96.0 (authenticated as daveaddams91-dev, scopes gist,
  read:org, repo, user, workflow). No LaTeX toolchain locally (pdflatex absent); CI will
  compile via GitHub Actions. No proof assistants installed.
* Network access to arXiv (HTML pages) works; PDF fetch is blocked in this environment
  (content-type rejected); ar5iv mirror used for Gu's Brouwer-conjecture proof text.

## Phase 2 — Candidate discovery (done)
Swept math.CO + math.NT "new" listings (2026-11-16) and cross-checked status of every
eligible conjecture. Notable eliminations (see `docs/portfolio.md`):

1. TxGraffiti Z(G) ≤ α(G)+1 for connected cubic G ≠ K₄ — REFUTED 2026-07 (arXiv:2607.23664;
   24-vertex counterexample with α=9, Z=11). Do NOT claim open.
2. Bencs–Csikvári F(G) ≤ ∏ dᵢ (δ ≥ 3) — REFUTED Nov 2026 (arXiv:2611.18076). Do NOT claim open.
3. Haemers Laplacian toughness equality — RESOLVED Nov 2026 (arXiv:2611.18193).
4. Payne antipodal planes: extension past s=14 blocked by the open 2-(121,16,2) biplane problem.

## Phase 3 — Target selection (done)
Selected the §5 open problem of arXiv:2611.18076 (comparison of U_d vs U_μ). Portfolio and
honest scoring in `docs/portfolio.md`. Explicitly accepted partial-attack scope.

## Phase 4 — State-of-the-art reconstruction (done)
Full text of source paper read (two independent fetches). Key facts recorded in
`docs/problem_statement.md`. One early design mistake: the regular-graph closed form for
U_d was mis-derived with exponent n−r+1; corrected after brute-force check (K_{2,2} must
give 21). Second bug: multipartite Cayley tree count applied with t = total parts gave
2 for type (1,1,0); corrected to use nonempty parts only; cross-check vs brute force
(1083 = 1083 for K_{2,2,2}).

## Phase 5 — Strategy generation (done)
* Strategy A: attempt a full characterization over complete multipartite graphs → proved
  tractable for equal parts; abandoned for unequal/t=2-unequal due to non-monotone sign
  (K_{3,4}: U_μ smaller; K_{3,6}: U_d smaller). RESULT: partial theorem, not characterization.
* Strategy B: direct attack on the whole open problem (all graphs) → infeasible; no viable
  structural route found; would require resolving #P-hard enumeration in general. Abandoned.
* Strategy C: SAT verification of the counterexample claim → replaced by exact integer
  arithmetic (EGF formula two ways + brute force for small b), which is strictly stronger.

## Phase 6 — Proof development (in progress)
* Theorem 1: fully proved (see `proofs/theorem_1.md`). Finite exact verification covers
  st ≤ 54 (120 pairs); analytic tail argument for st ≥ 55; quantitative corollary
  U_μ/U_d ≤ e⁴/(st).
* Conjecture 1: OPEN (labeled conjecture). Evidence table computed to b = 33, a ≤ 8.

## Phase 7 — Counterexample / computation (done)
* F(K_{3,b}), b = 3..19, exact integers; K_{3,14} minimal violation point verified (b ≤ 13 ok).
* F(K_{3,14}) = 13 186 891 776 = Wu–Lu–Dong's value (independent match).
* 140-pair exact comparison table for K_{a,b}, 1 ≤ a ≤ b ≤ 12; flip thresholds a ≤ 8,
  b ≤ 33; a = 8 deviates from the a²/2 pattern (flip at 33, not 32).
* F formula cross-validation: EGF vs brute force (4 families), Laplacian spectrum vs numpy,
  τ vs matrix-tree theorem, μ vs networkx. All match.
* Theorem 1 verification: 120 exact pairs (st ≤ 54); arbitrary-precision scan to s,t < 120
  (worst log-ratio −2.07 at (2, 28)); analytic tail proved.

## Phase 8 — Generality audit (done)
s = 1 case was added after auditor found the original proof silently excluded complete
graphs. Closed form (6) was initially mis-displayed with exponent n−r+1 — caught by the
K_{2,2}=21 anchor and corrected. L4 hypothesis n ≥ r+2 relaxed to n ≥ r+1 after the K₃
boundary case was double-checked.

## Phase 9 — Independent reconstruction (done)
Three independent reconstructions (A: crude bracketing with τ product formula; B: two
double-implementation grids; C: K_t case) all reproduce the theorem. See
docs/phase9_reconstruction.md.

## Phase 10 — Adversarial review (done; Rounds 1 and 2)
Round 1 found: the (6) exponent bug, the s = 1 gap, framing/significance inflation risks,
loose rate. Round 2 closed all blocking objections; residual items (no external
verification; rate non-sharpness; full characterization open) documented.
Reviewers are simulated personas; agreement is NOT independent verification.

## Phase 11 — Novelty audit (done)
Searches documented in docs/novelty_audit.md. No prior comparison of the two bounds on
complete multipartite graphs was identified; the tool (EGF) is standard (Székely 2004;
Sung Sik 2013). Residual risk of an undiscovered prior statement recorded as U-N1.

## Phase 12 — Strengthening (done, conservatively)
Theorem extended from s ≥ 2 to all s ≥ 1 (K₂ = K₃ equality; K_t, t ≥ 4 strict).
Quantitative rate included. No overreaching generalization attempted.

## Phase 13 — Final manuscript (done)
`paper/main.tex` (+ auto-generated table appendix). PDF to be produced by CI.

## Phase 14 — Final release audit
CI is green on `main` (python-checks: all tests pass; latex-build: 7-page PDF built and
uploaded as artifact `paper-pdf`). Remote HEAD = local HEAD. PDF artifact downloaded and
verified (no broken references; Theorem 1/Proposition 1/Proposition 2 numbering
consistent). S-tier verdict: NO (see results/theorem_status.md). Final commit: 8e09a97.

## Known remaining uncertainties
* Whether the sign flip in K_{a,b} has a closed form (not claimed either way).
* Whether log(U_d/U_μ) → ∞ for fixed a — plausible numerically, not proved.
* Whether complete multipartite unequal-part cases admit any clean classification (open).
* U-N1: possible undiscovered prior statement of Theorem 1 (2026-11 arXiv burst).
* No external party has checked any step.
