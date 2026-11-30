# A shorter normality test for squarefree monomial ideals

[![Repository verification](https://github.com/DannyExperiments/squarefree-short-normality-test/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/squarefree-short-normality-test/actions/workflows/verify.yml) [![Exact diagnostic](https://github.com/DannyExperiments/squarefree-short-normality-test/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/squarefree-short-normality-test/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/squarefree-short-normality-test/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/squarefree-short-normality-test/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/squarefree-short-normality-test/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/squarefree-short-normality-test/actions/workflows/pdf.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24666147-blue)](https://doi.org/10.5281/zenodo.24666147)

For a squarefree monomial ideal with q minimal generators, must one test the power q−1 for normality? Testing powers 2 through q−2 suffices. The proof gives a recurrence for the integral closures of all the higher powers.

[Paper (PDF)](paper/main.pdf) · [Proof](proof/PROOF.md) · [Original question](https://arxiv.org/abs/2602.05076) · [Literature audit](audits/LITERATURE.md)

## Explore the proof in 3D

![Illustrated mathematical example](figures/guide.gif)

[Download the interactive guide](figures/guide.html) and open it locally to rotate the example.

Height is the fractional exponent on a coordinate touched by one, two, three or four generators. The orange segment reaches the least allowed integer. The common coordinate requires only three copies.

## Verification

The partial Lean check covers the denominator-cleared coordinate rounding lemma. [Replay instructions](REPRODUCIBILITY.md) · [Mathematical review](audits/REFEREE.md) · [AI disclosure](AI_DISCLOSURE.md)
