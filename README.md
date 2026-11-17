# conjecture-research — Spanning Forests: Exact Bounds and a Strict Comparison for Multipartite Graphs

**Research status: honest research note. This is NOT a resolution of any famous conjecture,
and it is NOT an "S-tier" result.** See "What this is / is not" below.

## What this repository contains

* A self-contained research note proving that, for every complete multipartite graph
  K(s^t) (t ≥ 2 parts of size s ≥ 1), the Laplacian-type forest bound of Chebotarev–Shamis /
  Wu–Lu–Dong is **strictly tighter** than the degree-sequence forest bound of Wu–Lu–Dong —
  except for K₂ and K₃, where equality holds (those are the known equality cases).
  Quantitative rate: U_μ/U_d ≤ e⁴/(st) for st ≥ 55 (s ≥ 2).
* An exact, cross-validated enumeration framework for spanning forests of complete
  multipartite graphs (EGF method, independently cross-checked against brute force).
* An independent exact verification of the K₃,₁₄ counterexample to the Bencs–Csikvári
  spanning-forest conjecture (F(K₃,₁₄) = 13 186 891 776 > 14³·3¹⁴), plus minimality of b = 14
  **within the family K_{3,b}**.
* The complete exact comparison table of the two bounds for K_{a,b}, 1 ≤ a ≤ b ≤ 12, and
  flip thresholds for a ≤ 8 up to b ≤ 33 (no closed form claimed; a = 8 violates the
  apparent a²/2 pattern).
* Full research record: dossier, log, proof ledger, adversarial reviews (simulated
  personas), novelty audit, verification report.

## What this is / is not

* **Is:** a partial answer, for a symmetric family, to an explicit open problem posed by
  Wu, Lu & Dong ("Upper bounds for the number of spanning forests of a graph",
  arXiv:2611.18076v1, Section 5, "Further discussion"): *"a complete characterization of
  graph classes in terms of the relative sizes of these two upper bounds."* A complete
  characterization remains open.
* **Is not:** a resolution of the Bencs–Csikvári conjecture (that was already disproved by
  the source paper); a proof of any new major theorem; a claim of priority over the source.
* **S-tier assessment: NO.** Correctness is (we believe) high; significance is modest.
  See `results/theorem_status.md` for the honest scoring.

## Main theorem (proved)

**Theorem 1.** Let K(s^t) be the complete multipartite graph with t ≥ 2 parts of size s ≥ 1.
Then (i) K₂ and K₃ have U_μ = U_d; (ii) otherwise U_μ(K(s^t)) < U_d(K(s^t)) strictly;
(iii) for s ≥ 2 and st ≥ 55, U_μ/U_d ≤ e⁴/(st).

Here U_d(G) := ∏_{i≥2}(d_i+1−2h_i) (Wu–Lu–Dong Thm 1.4) and
U_μ(G) := τ(G)((1+μ⁻¹)ⁿ − μ⁻ⁿ) (their Thm 1.6); μ = algebraic connectivity, τ = spanning
trees. Full proof: `proofs/theorem_1.md`.

## Reproducing everything

```bash
python -m pip install sympy networkx numpy mpmath
python experiments/tests/crosscheck.py          # EGF vs brute force; τ vs matrix-tree; spectrum vs numpy
python experiments/src/verify_theorem1.py        # 120 exact pairs (st ≤ 54) + s = 1 cases + mp window
python experiments/src/table_kab.py              # K_{a,b} exact comparison table (1 ≤ a ≤ b ≤ 12)
python experiments/src/forests.py                # library (imported, not run)
python -m pytest experiments/tests -q            # unit tests (CI also runs these)
```

Paper (LaTeX) compiles with `pdflatex paper/main.tex` (also compiled in CI via GitHub Actions
using xu-cheng/latex-action).

## Repository layout

```
README.md  LICENSE  CITATION.cff
docs/            problem_statement.md  literature_review.md  novelty_audit.md
                 research_log.md  portfolio.md  proof_ledger.md
                 adversarial_reviews.md  adversarial_reviews2.md  phase9_reconstruction.md
paper/           main.tex  references.bib  figures/
proofs/          definitions.md  lemmas.md  theorem_1.md
experiments/     src/forests.py  src/verify_theorem1.py  src/table_kab.py  ...
                 tests/test_core.py
results/         theorem_status.md  verification_report.md
.github/workflows/ci.yml
```

## Honesty & status ledger

Every claim in this repository is labeled: proved / exact-verified / numerically-verified /
conjecture / heuristic / known-result. See `results/theorem_status.md` for the master list.
Software correctness ≠ mathematical correctness; CI passing means only that the configured
checks passed — it does not constitute proof of any theorem.

## Contact / attribution

Research agent output by autonomous system; human verification requested before any use
beyond scholarly discussion. The source open problem is due to Tingzeng Wu, Shuxin Lu and
Xiangshuai Dong (arXiv:2611.18076). If this repository helps you, cite the sources in
`paper/references.bib`.
