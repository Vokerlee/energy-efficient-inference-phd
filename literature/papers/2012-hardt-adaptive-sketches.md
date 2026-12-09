# How Robust are Linear Sketches to Adaptive Inputs?

- Citation key: `hardt2012adaptivesketches`.
- Authors: Hardt, Moritz; Woodruff, David P.
- Publication: arXiv preprint 1211.1056v1, submitted 2012-11-05.
- Source: [record](https://arxiv.org/abs/1211.1056v1); [full text](https://arxiv.org/html/1211.1056v1).
- Reviewed: 2026-11-15. Status: **full-text focused reading**.
- Reading focus: Introduction, adaptive-input discussion, Section 1.1 Theorem 1.1, and Section 2 definitions.
- Version detail: The downloaded v1 PDF is internally dated 2018-10-29; retain the arXiv identifier/version when citing.
- Evidence: Worst-case theoretical limitations of linear sketches under adaptive queries.

## What it establishes

Constructs adaptive queries on which low-dimensional linear norm sketches fail.
An input chosen using previous sketch answers need not satisfy guarantees
proved for inputs independent of the sketch.

## Relevance to our goals

Reusing a norm estimator to select numerical actions creates a dependence
requiring analysis. Independent monitoring and adversarial examples are useful
evaluation controls.

## Limits and transfer conditions

The attack theorem does not show that a particular inference controller fails
on natural workloads. Fresh independent randomness restores the fixed-input
assumption for an input selected before that draw. Reuse across subsequent
choices requires a separate simultaneous or dependence argument. For a finite
family of residuals fixed before sampling, a union bound can cover an adaptively
selected member; this does not assert robustness to arbitrary adaptive inputs.

Comparison clarification, 2026-12-09: distinguish an arbitrary feedback-selected
residual support from a predetermined correction-prefix family. The standard
finite-family argument is not itself a new theorem or a contradiction of this
paper's worst-case result.
