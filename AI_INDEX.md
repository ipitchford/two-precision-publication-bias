# AI index: What two study precisions can reveal about publication bias (v0.1.0-candidate)

Machine-oriented map of claims, evidence and limits. Human readers should start with [README.md](README.md) and the paper
[manuscript.pdf](manuscript.pdf). Source [manuscript.tex](manuscript.tex) holds Sections 1-3 (introduction, model, two-design
threshold), Section 6 (Gaussian effects), Section 10 (what an analyst can conclude), the AI-use statement "Data, code and authorship"
and the bibliography; it inputs [tails.tex](tails.tex) (Sections 4-5: the matching construction and tail restrictions),
[designs.tex](designs.tex) (Section 7: many designs), [bands.tex](bands.tex) (Sections 8-9: the band test and finite-sample cost)
and [three.tex](three.tex) (Appendix A: three designs). DOI 10.5281/zenodo.24786476 (concept 10.5281/zenodo.24786475).
Status: unrefereed candidate; internal AI-assisted review (Claude panel and re-review; Codex gpt-6-astra adversarial review and
proof audit) and replayed checks only.

## Model and notation

True effect Theta ~ F, independent of the design; known standard error sigma, precision a = 1/sigma; Z = a Theta + E with E ~ N(0,1);
publication probability w(Z), the same for every design. Published experiment: the law of (a, Z) among published studies. Registry
experiment: additionally the design frequencies and publication counts. Two designs: standard errors s < t.

## Claims and where they are proved

| ID | Claim | Location | Evidence |
|---|---|---|---|
| MATCH | Matching density ratios give observationally equivalent models (explicit selectors) | Lemma 1 | written proof |
| LIGHT | Two standard errors identify F and w (up to scale) if every candidate law has E exp(Theta^2/(2st)) finite | Theorem 2 | written proof |
| SUBG | Sub-Gaussian effects: variance proxy below st identifies; every proxy above st fails | Corollary 3 | written proof; grid checks in [extensions-certificate.txt](extensions-certificate.txt) |
| SKEW | Beyond the threshold one registry is compatible with a continuum of means of both signs, rules smooth and strictly increasing in signed z; exact instance s = 1, t = 2, v = 4, means in [-0.691, 0.691] | Theorem 5, Section 4, Figure 1 | written proof; [certificate.txt](certificate.txt), extensions-certificate.txt |
| TAILS | Known ratio of tail publication limits (e.g. symmetric selection nondecreasing in abs(z)) identifies with arbitrary tails | Proposition 6 | written proof |
| ASYM | Selection increasing in abs(z) on each side, tails unrestricted: sign of the mean can fail (rule values in [1/8, 1/2], tail ratio in [1/3, 3]; rates 0.1955 and 0.1774) | Proposition 7 | written proof; extensions-certificate.txt |
| NORMAL | Gaussian effects: exact duality (m, v) <-> (-st m/v, s^2 t^2/v) at two designs; a third design resolves it; derivative duality (m, v) <-> (-m/v, 1/v) | Theorem 8, Section 6 | written proof; certificate.txt |
| STEP | Step selection with finitely many cut-offs identifies from one standard error | Proposition 9 | written proof |
| INF | Discrete designs accumulating at a finite point or with sum a_j^(-2) infinite identify arbitrary laws (covers sigma = c/sqrt(n)) | Theorem 10 | written proof |
| BANDS | Two precision bands have equal published z-laws iff every effect is zero; exact permutation KS test | Proposition 11, Section 8 | written proof; [band_test.py](band_test.py), [band-test-certificate.txt](band-test-certificate.txt) |
| POWER | Power bound (DKW with Massart's constant): KS distance 0.2 needs 732, 0.1 needs 2,925 published studies per band (level 0.05, power 0.8) | Proposition 12 | written proof; extensions-certificate.txt |
| NOUNIF | No test has uniform power over all selection rules | Proposition 13 | written proof |
| THREE | Three designs: a Gaussian law compatible with the data is unique among all laws | Theorem 14, Appendix A | written proof; [operator-grid-certificate.txt](operator-grid-certificate.txt) (1176 rational cases) |
| FINITE | Third design at SE 3: K^2 = 27/130; per-study chi-square bound 0.0026; total variation below 1/2 for fewer than 263 studies | Section 9 | extensions-certificate.txt |

Numerical checks ([quadrature-output.txt](quadrature-output.txt): 30 convolution checks, maximum discrepancy 1.39e-17) confirm
identities only; the general theorems rest on the written proofs.

## Evidence

- [verify.py](verify.py) -> certificate.txt; [verify_extensions.py](verify_extensions.py) -> extensions-certificate.txt;
  [verify_operator_grid.py](verify_operator_grid.py) -> operator-grid-certificate.txt; [verify_band_test.py](verify_band_test.py)
  followed by `band_test.py example-published-studies.csv --cutoff 3/4` -> band-test-certificate.txt (p = 1/35);
  [quadrature.py](quadrature.py) -> quadrature-output.txt; [draw_witness.py](draw_witness.py) -> [witness.pdf](witness.pdf).
  Each script exits nonzero on failure, also under python -O.
- [tools/compare_outputs.py](tools/compare_outputs.py): output comparison (byte-identical, except the maximum-discrepancy value in
  quadrature-output.txt, which must stay below 1e-12).
- [requirements.txt](requirements.txt): pins. [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md), [ENVIRONMENT.txt](ENVIRONMENT.txt): release
  replay; [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md): internal review; [RESEARCH_GATES.json](RESEARCH_GATES.json): contribution map,
  sources and limitation records.

## Credit and limits

- Credit: Andrews and Kasy (model, interval theorem, step-function identification); Ganong, Garg and Kasy (two-standard-error illustration, Appendix F band plots); Chabe-Ferret (noted the missing uniqueness step); Card and Krueger, Stanley, Egger et al. (size-significance tests); Jamison (product scalings); Azzalini (skew-normal); Massart (DKW constant); Miao et al. and d'Haultfoeuille (shadow variables).
- Practical reading: Applied fits use step selection, which is identified anyway; Andrews and Kasy's Proposition 3 is unaffected and independently re-proved; no published estimate changes. With two standard errors and an unrestricted publication rule, the density ratio alone does not pin down the effect distribution. The 2019 supplement remark (Gaussian effects, first derivative in precision) is narrowed in the same way.
- Scope: the maintained Andrews-Kasy model (known standard errors, Gaussian sampling error, effects independent of precision, one publication rule for all designs). How often meta-analyses have few standard-error levels is not measured; no empirical re-analysis; no power comparison with Egger or PET tests. Unrefereed candidate.
- No human referee, independent reproduction or proof-assistant formalisation. Literature check of limited scope (OpenAlex forward
  citations of Andrews and Kasy 2019 and keyword searches, December 2026).

## Replay and records

Commands in [README.md](README.md). CI: [.github/workflows/replay.yml](.github/workflows/replay.yml). Hashes:
[MANIFEST.sha256](MANIFEST.sha256). Licences: [LICENSE.md](LICENSE.md); citation: [CITATION.cff](CITATION.cff); deposit
metadata: [.zenodo.json](.zenodo.json).
