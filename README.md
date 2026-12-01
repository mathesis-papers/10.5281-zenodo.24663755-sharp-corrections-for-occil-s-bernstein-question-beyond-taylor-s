# Sharp corrections for Occil's Bernstein question: beyond Taylor's counterexample

**Authors:** Haobo Ma, Wenlin Zhang

We extend Jessica Taylor's counterexample to Peter Occil's two convex Bernstein corrections, posed in the first item after the final ‘Prove or disprove’ in ‘Other Questions’ of the 17 October 2026 version of Open Questions on the Bernoulli Factory Problem. For symmetric strictly convex quadratics, both proposed increments have a negative Bernstein coefficient in every representation degree. For convex functions with M-Lipschitz derivative, the least constant c that makes the increment from B_n f − c/n to B_m f − c/m coefficientwise nonnegative in degree m > n is M floor(m²/4)/[2m(m−1)]. The bound uses the variance of sampling without replacement and gives uniform convergence from below. It yields the sharp dyadic constant M/6 starting at n = 2 and recovers Occil’s M/7 starting at n = 4.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24663756](https://doi.org/10.5281/zenodo.24663756)
- Concept DOI: [https://doi.org/10.5281/zenodo.24663755](https://doi.org/10.5281/zenodo.24663755)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [occil-convex-bernstein-corrections](https://mathesis-omega-research.apps.chrono-ai.fun/papers/occil-convex-bernstein-corrections?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Sharp corrections for Occil's Bernstein question: beyond Taylor's counterexample. Mathesis, version 2. https://doi.org/10.5281/zenodo.24663756

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/23c6f709757dbfa225e07c5a6a38b5aafbab81ca/D5/S3/Analytic/SeriesInequalities/OccilBernsteinCorrectionRefutation.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/23c6f709757dbfa225e07c5a6a38b5aafbab81ca/D5/S3/Analytic/SeriesInequalities/OccilBernsteinCorrectionRefutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
