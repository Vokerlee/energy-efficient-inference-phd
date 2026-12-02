# Understanding LLM Quantization through Activation-Guided Compensation and Orthogonal Residuals

- Citation key: `narita2026quantizationresiduals`.
- Authors: Yamato Narita; Issei Sato.
- Source: [primary text](https://arxiv.org/html/2609.21450v1); [record](https://arxiv.org/abs/2609.21450v1).
- Version: arXiv:2609.21450v1, author preprint.
- Reviewed: 2026-12-02. Status: **primary full-text focused reading**.
- Reading focus: Sections 3–4 and the calibration/configuration description in Section 5; proofs not independently rederived.

## Findings, relevance and limits

Separates local weight–activation reconstruction error into a weight-compensable component and an orthogonal residual. Bounds for persistent channel outliers motivate randomized Hadamard signs; a second-moment relaxation motivates channel scaling. L2-SmoothRot combines runtime transforms with calibration-based sign selection and scaling preparation, without backpropagation.

This constrains novelty claims for residual decompositions, moment-based balancing and random-sign interference control. Runtime execution of a prepared transform is distinct from autonomously selecting its parameters on the current block. The LLM results neither prove a Winograd error predictor nor establish target systolic energy savings. A proposed convolution controller must identify its observable statistics, preparation, buffering and transform cost, and verify complete-model quality. We have not reproduced the reported results or checked every proof.
