# Why Pay More When You Can Pay Less: A Joint Learning Framework for Active Feature Acquisition and Classification

- Citation key: `shim2017featureacquisition`.
- Authors: Hajin Shim; Sung Ju Hwang; Eunho Yang.
- Version: arXiv1709.05964v1, 18 September 2017.
- Source: [primary text](https://arxiv.org/html/1709.05964).
- Reading: full-text focused, Section 3 and Section 3.1, 2026-12-10; results unreproduced.

## Mechanism and comparison boundary

A learned acquisition policy sequentially selects missing feature values or stops and classifies. The objective combines prediction loss and feature cost; policy and classifier are trained jointly with a representation of observed values and their mask.

Input-dependent acquisition and a learned stop action are established methods. Applying them to choosing activation statistics needs a different, explicit numerical contract and an accounting of circuit work, buffering and data movement. The classifier's empirical loss/cost tradeoff is not a worst-case activation-error guarantee. This source is a foundational acquisition comparator, not evidence that a specific hardware precision controller is covered or novel.
