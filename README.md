# What two study precisions can reveal about publication bias

A sharp heterogeneity threshold, tail conditions and an exact test.
Research candidate, December 2026. Author: Anonymous. Start with **manuscript.pdf**.
DOI: [10.5281/zenodo.24786476](https://doi.org/10.5281/zenodo.24786476) (all versions: [10.5281/zenodo.24786475](https://doi.org/10.5281/zenodo.24786475)). Web page: https://evidencepress.org/releases/two-precision-publication-bias/

## What the paper is about

Published studies are a selected sample: a result is more likely to appear in print when it is statistically significant. Andrews and Kasy (2019) showed that the distribution of true effects and the publication rule can both be recovered from published estimates when study standard errors vary over an interval. This paper asks what can be recovered when studies come in only a few precision levels, keeping their model: known Gaussian sampling error, effects independent of precision, and one unknown publication rule that depends on the signed z-statistic.

Main results:

- Two standard errors s < t identify the effect distribution whenever every candidate law has E exp(Theta^2/(2st)) finite; for sub-Gaussian effects, a variance proxy below st. The coefficient 1/(2st) cannot be lowered: beyond it, one population of registry records is compatible with means of both signs.
- Two standard errors identify effect laws with arbitrary tails if the ratio of the limiting publication probabilities in the two tails is known, as under symmetric selection that does not decrease with |z|. Selection that merely increases with |z| on each side of zero is not enough.
- With Gaussian effects, two standard errors leave an exact duality (m, v) <-> (-st m / v, s^2 t^2 / v); three resolve it, and certify a Gaussian law against every alternative. Step selection with finitely many cut-offs identifies the effect law from one standard error.
- Discrete designs, including standard errors proportional to n^(-1/2) at all large sample sizes n, identify arbitrary effect laws.
- The published z-distributions in two precision bands coincide exactly when every true effect is zero. This gives an exact permutation test with an explicit power bound; no test has uniform power over all selection rules.

With two standard errors and an unrestricted publication rule, the density ratio used in a recent illustration (Ganong, Garg and Kasy, 2026) does not by itself pin down the effect distribution. No published estimate changes.

## Reproduce the checks

Python 3.12 with SymPy 1.14.0 (verify.py, verify_extensions.py); the other checks use the standard library, and the figure script uses NumPy, SciPy and Matplotlib. Each script exits with an error if a check fails, also under `python -O`. Use one BLAS/OpenMP thread.

~~~sh
python -O verify.py                    # closed-form identities      -> certificate.txt
python -O verify_extensions.py         # added results and numbers   -> extensions-certificate.txt
python -O verify_operator_grid.py      # exact rational three-design gaps -> operator-grid-certificate.txt
python -O verify_band_test.py          # exhaustive check of the test -> band-test-certificate.txt
python -O band_test.py example-published-studies.csv --cutoff 3/4
python -O quadrature.py                # numerical convolution checks -> quadrature-output.txt
python draw_witness.py                 # redraws witness.pdf (Figure 1)
tectonic manuscript.tex                # or run LaTeX twice
~~~

The checks confirm identities and worked examples; the general theorems rest on the proofs in the paper.

## Files

- manuscript.tex, tails.tex, designs.tex, bands.tex, three.tex: LaTeX source; manuscript.pdf: the paper; witness.pdf: Figure 1.
- verify.py, verify_extensions.py, verify_operator_grid.py, verify_band_test.py, quadrature.py: checks, with their saved outputs (*.txt).
- band_test.py: the exact permutation Kolmogorov-Smirnov test across two precision bands. One row of the input CSV must be one independent published study. example-published-studies.csv is a deliberately artificial eight-study example (p = 1/35).
- draw_witness.py: draws Figure 1.

## Status and licence

Unrefereed research candidate. The research, proofs and text were prepared with substantial assistance from AI systems and checked by AI-assisted internal review, an AI adversarial proof audit and replayed computations. Text CC0-1.0; code MIT.
