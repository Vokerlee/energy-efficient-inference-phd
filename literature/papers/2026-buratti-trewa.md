# Token Reduction in Vision Transformers via Discrete Wavelet Decomposition

- Citation key: `buratti2026trewa`.
- Authors: Christopher Buratti; Michele Marchetti; Federica Parlapiano; Davide Traini; Domenico Ursino; Luca Virgili.
- Publication: ICPR2026, LNCS16814, pp.583–597; first online4August2026.
- Source: [primary record](https://link.springer.com/chapter/10.1007/978-3-032-31654-7_39).
- Reviewed:2026-12-04; access scope explicitly limited below.

## Mechanism and comparison boundary

TREWA selects wavelet reduction depth using current classification-token attention entropy relative to the batch. It forwards approximation coefficients rather than restoring all original tokens. This is a direct comparator for input-dependent wavelet row reduction, not merely a fixed offline compression map.

The indexed anonymous preprint describes batch mean/std entropy thresholds, low-frequency retention and powers-of-two depth choices. Its discussion explicitly identifies the classification-token dependency and batch-size-one limitation. These details belong to the inspected preprint and must not be silently attributed to an unseen final implementation. Publisher metadata/abstract confirms the final title, authors and conference; the complete published chapter was inaccessible. Primary preprint: https://openreview.net/pdf?id=jdu24QufJY (indexed Sections3.2,4.1,5.3,6; direct access presented a browser challenge).

Useful boundary: compare token-geometry changes, decision statistics, training/evaluation and batch assumptions before transferring to a matrix receiver. TREWA does not establish our particular local integer error ledger, dense output restoration, variable-width packet or resource schedule. Their absence from the inspected text is not proof of novelty.
