# Review summary (internal, AI-assisted)

This summary records the internal review of version 0.1.0-candidate. It is not peer review. The reviewers were AI systems
working from the manuscript, its code and the cited sources.

## What was done (3 December 2026)

1. A Claude review panel covering five roles (editor, methodology, domain, perspective, devil's advocate), in three reports.
2. A Codex (gpt-6-astra) adversarial review of the original manuscript, asked for the strongest counterexample or gap. It found
   no mathematical error and one overclaim (the abstract's sharpness statement), which was restricted to rules monotone in the
   signed z-statistic.
3. A clean replay of every shipped check from a fresh copy.
4. One revision round (below), then a Claude re-review of everything that changed and a Codex audit of the new and rewritten
   proofs. Every round-2 item was actioned. No open correctness issue remains.

## Main objections and responses

- Framing: the abstract and introduction now lead with the structural result (a map from assumptions to designs and a sharp
  threshold). The point about the two-standard-error illustration is stated narrowly: with two standard errors and an
  unrestricted publication rule, the density ratio alone does not pin down the effect law. Applied fits use step selection,
  which identifies from one standard error; Andrews and Kasy's Proposition 3 is unaffected; no published estimate changes.
- Sources: the 2019 supplement remark is quoted exactly and the derivative duality shown to be the st = 1 case; Chabe-Ferret is
  credited for noting the missing uniqueness step.
- Readability: introduction rewritten context first, Table 1 added, every section opens with its purpose, clashing symbols renamed.
- Band test: the normal-score extension is restricted to bands formed from a design variable fixed in advance; the
  non-rejection caveat and the absence of a power comparison with Egger or PET tests are stated.
- Code: every check raises an explicit error, so failures are caught under python -O; verify_band_test.py runs under python -I.

## Extensions added in revision

Corollary 3 (sub-Gaussian reading, sharp), Proposition 7 (asymmetric two-sided selection does not identify), Proposition 9 (step
selection identifies from one standard error), Propositions 12 and 13 (power bound; no uniform power), Remark 4 and the
finite-sample reading at a third design (Section 9).

## Not done

Necessity of the pairwise condition; global identification at three designs between two non-Gaussian laws; sparse designs
n = 2^j; a power comparison with Egger or PET tests; how often meta-analyses have few standard-error levels.
