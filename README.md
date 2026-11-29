# A four-point counterexample for the farthest-of-two stationary-law map

[![Repository verification](https://github.com/DannyExperiments/four-point-markov-counterexample/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/four-point-markov-counterexample/actions/workflows/verify.yml)
[![Exact replay](https://github.com/DannyExperiments/four-point-markov-counterexample/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/four-point-markov-counterexample/actions/workflows/diagnostics.yml)
[![Partial Lean verification](https://github.com/DannyExperiments/four-point-markov-counterexample/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/four-point-markov-counterexample/actions/workflows/lean.yml)
[![PDF build](https://github.com/DannyExperiments/four-point-markov-counterexample/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/four-point-markov-counterexample/actions/workflows/pdf.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24639738-blue)](https://doi.org/10.5281/zenodo.24639738)

Start at one of four places. Draw two places independently from a probability distribution and travel to whichever is farther away. This rule gives a Markov chain. Now take its stationary distribution, use that as the sampling distribution, and repeat. Must almost every starting distribution eventually concentrate on just one or two places?

**No.** On the metric constructed here, an open set of starting distributions converges to limits assigning positive probability to all four places. This disproves Conjecture 5 of Aldous, Cruz and Feng for the farthest-of-two rule. The exceptional starting distributions occupy positive volume in the three-dimensional simplex.

[Read the paper (PDF)](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Complete proof](proof/PROOF.md) · [Original question, pp. 14–15](https://arxiv.org/pdf/2403.18153v1#page=14)

## Explore the proof in 3D

![Four starting distributions approach different positions on an interior fixed line. The camera rotates across the two transverse directions.](figures/guide.gif)

The green line consists of distributions of the form (s,t,t,s), where s+t=1/2. Applying the stationary-law map leaves each one in place. Near the center, offsets in two directions across the line shrink by factors of 2/3 and 4/5 to first order. The proof bounds the accumulated drift *along* the line as those offsets contract. That is the step that makes every nearby orbit converge to a full-support limit. [Illustrated guide and offline controls](figures/README.md)

## A worked example

Take (0.30, 0.20, 0.20, 0.30). The two outer-labelled coordinates 0 and 3 form one pair, and 1 and 2 form the other. From the first pair the probability of entering the second is 0.40. The probability of returning is 0.60. The stationary pair masses are therefore 0.60 and 0.40. Rank symmetry splits each equally, giving precisely the starting law. The open-basin argument also handles nonsymmetric small perturbations near the uniform law. [Proof and derivative calculation](proof/PROOF.md)

## Verification and scope

The exact Python replay counts ordered samples directly from six integer distances. Lean checks the uniform observer identity on distinct sample pairs, the fixed-line probability polynomial, all three character equations and the cleared-denominator stationary derivative multipliers. The manuscript proves smoothness and convergence. The result concerns a specific finite metric and the farthest-of-two stationary-law map. [Reproducibility](REPRODUCIBILITY.md) · [Lean scope](formalization/README.md) · [Mathematical and literature audit](audits/PRIORITY_AND_MATHEMATICS.md) · [Research disclosure](AI_DISCLOSURE.md)
