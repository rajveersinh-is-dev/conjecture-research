# Proof Ledger

Master status of every significant claim. Status tags:
**PROVED** = complete proof in this repository; **VERIFIED-EXACT** = exact rational computation,
two independent paths where applicable; **VERIFIED-MP** = arbitrary precision scan;
**KNOWN** = literature, cited; **CONJECTURE** = labeled open; **REFUTED** = disproved here or
in literature (counterexample given); **DO NOT OVERCLAIM** applies to all entries.

| ID | Claim | Tag | Evidence / location | Depends on |
|---|---|---|---|---|
| Felgrove | F(K_{3,14}) = 13 186 891 776 | VERIFIED-EXACT | `forests.py::F_forests_bipartite` (two-variable EGF + multivariate EGF agreement); value matches source Wu–Lu–Dong | EGF machinery (P3), bipartite Cayley |
| P-prop1 | 3 ≤ b ≤ 13 ⇒ F(K_{3,b}) ≤ 3^b b³ | VERIFIED-EXACT | same code path, b = 3…13 output | Felgrove |
| P-prop2 | K_{3,14} violates; minimal b in family = 14 | PROVED (via VERIFIED-EXACT table) | `proofs/theorem_1.md` §Proposition 2 | Felgrove, P-prop1 |
| T-1 | (i) K₂ = K₃ equality in both bounds | PROVED | `proofs/theorem_1.md`, Case s = 1 | KNOWN equality (source Thm 1.6); τ, μ formulas |
| T-1(ii)-1 | s ≥ 2, st ≤ 54 ⇒ U_μ < U_d | VERIFIED-EXACT | `experiments/src/verify_theorem1.py` asserts; 120 pairs | U_d code, U_μ code, crosscheck.py |
| T-1(ii)-2 | s ≥ 2, st ≥ 55 ⇒ U_μ < U_d | PROVED | analytic chain in `proofs/theorem_1.md` Steps 1–4 | L3, L4, L5 |
| T-1(iii) | s ≥ 2, st ≥ 55 ⇒ U_μ/U_d ≤ e⁴/(st) | PROVED | same chain, inequality (11) | T-1(ii)-2 |
| T-1(ii)-3 | s = 1, 4 ≤ t ≤ 20 ⇒ U_μ < U_d | VERIFIED-EXACT | verify_theorem1.py s = 1 block | U_d code, U_μ code |
| T-1(ii)-4 | s = 1, t ≥ 21 ⇒ U_μ < U_d | PROVED | same chain (G′ ≥ log t − 3) | L3 analog (Cayley), L4 |
| P3 | EGF formula for F(K(parts)) | PROVED (tool) | book-form; validated vs brute force | Stanley EC2 §5.2; multipartite Cayley |
| C4 | ∃ least B(a) flip, a ≥ 3 | CONJECTURE | exact data a ≤ 8, b ≤ 33 | K table; source asymptotics |
| Regulareq | K_{s,s}: U_μ < U_d (s ≥ 2) | KNOWN | Wu–Lu–Dong §5 | their inequality chain |
| Nogo | K(s^t) are not extremal for U_d-equality | PROVED (trivial) | multipartite ≠ stars/double stars/G(t₁,t₂,t₃) except small degenerate | source Thm 1.4 characterization |
| NoLambda | Gu's equality case K_{m×r} not equality in t ≥ d/λ − 1 | VERIFIED (spot check) | λ computations K_{m×r}; SRGs not addressed | Gu 2021 |
| Table-1 | K_{a,b} sign table, a ≤ b ≤ 12 | VERIFIED-EXACT | `table_kab.py` output | U_d/U_μ code |
| Flip | flip thresholds b_min(a) = 3, 5, 8, 13, 18, 25, 33 (a = 2..8) | VERIFIED-EXACT | threshold_probe scripts | Table machinery |
| (not ours) | Bencs–Csikvári conjecture δ ≥ 3 | REFUTED (literature) | arXiv:2611.18076 §1 | their K₃,₁₄ construction |
| (not ours) | Haemers toughness equality | RESOLVED (literature) | arXiv:2611.18193 | Li–Ku |

**Nothing in this ledger is promoted to "known new theorem classically significant" claims
outside the stated scopes.** Proposition 2's "tail" and Conjecture 1 statistics beyond a ≤ 8
remain open; see `docs/phase9_reconstruction.md` and `docs/research_log.md`.
