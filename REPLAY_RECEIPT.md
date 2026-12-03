# Replay receipt (v0.1.0-candidate)

Replayed by the publisher on 3 December 2026 from a fresh copy of the approved candidate, working directory = package root,
`python3 -I -O`, one BLAS/OpenMP thread, CPython 3.12.11 (printed inside the run; see ENVIRONMENT.txt).

| Script | Exit | Output | Result |
|---|---|---|---|
| verify.py | 0 | certificate.txt | byte-identical |
| verify_extensions.py | 0 | extensions-certificate.txt | byte-identical |
| verify_operator_grid.py | 0 | operator-grid-certificate.txt | byte-identical |
| verify_band_test.py, then band_test.py example-published-studies.csv --cutoff 3/4 | 0, 0 | band-test-certificate.txt | byte-identical (p = 1/35) |
| quadrature.py | 0 | quadrature-output.txt | byte-identical |
| draw_witness.py | 0 | witness.pdf | identical apart from the PDF CreationDate |

Negative controls (each under `python3 -I -O`, all exit 1): verify.py with the critical-variance slope identity changed;
verify_extensions.py with the tail ratio changed; verify_band_test.py with the worked-example p-value changed; the comparator
(tools/compare_outputs.py) with the quadrature discrepancy raised above its bound.

After the replay only the DOI line on the title page (manuscript.tex, rebuilt manuscript.pdf; PDF text otherwise unchanged), the
README DOI line and the release records were added. The scripts and their outputs are byte-identical to the replayed candidate.
GitHub CI on Linux reruns every check, the comparison and the negative controls.
