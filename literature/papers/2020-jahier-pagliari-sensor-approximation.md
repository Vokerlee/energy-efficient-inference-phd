# On the impact of smart sensor approximations on the accuracy of machine learning tasks

- Citation key: `jahierpagliari2020sensor`.
- Authors: Daniele Jahier Pagliari; Massimo Poncino.
- Publication: 2020, Heliyon 6(12), e05750.
- Source: [primary text](https://iris.polito.it/retrieve/e384c432-e35a-d4b2-e053-9f05fe0a1d67/PIIS2405844020325937.pdf).
- Reviewed: 2026-12-08. **Partial primary reading: PDF abstract/introduction and indexed Section 3.2.1. Later full-method retrieval failed; complete evaluation not independently inspected.**

## Established nearby principle

Studies signal alteration before machine-learning processing, including
approximate differential encoding. The inspected Section 3.2.1 combines XOR
coding of successive samples with low-bit rounding to reduce serial transition
counts. Thus changing numerical representations for lower communication
activity is an established principle.

## Relevance and limits

This supplies a comparator for bounded-error, history-dependent encoding.
It does not establish a current activation-grid rounding algorithm for an
integer matrix pipeline. Sensor input processing and intermediate network
activations have different consumers and error propagation.

Reported sensor-link savings cannot be applied to an on-chip matrix datapath.
Compare lossless coding, approximation error and the actual affected energy
component separately. Full algorithm and experimental inspection remain needed
before reproducing the exact codec or adopting its quantitative results.
