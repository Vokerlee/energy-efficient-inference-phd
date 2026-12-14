# Decision-Focused Sequential Experimental Design: A Directional Uncertainty-Guided Approach

- Citation key: `wan2026decisiondesign`.
- Authors: Beichen Wan; Mo Liu; Paul Grigas; Zuo-Jun Max Shen.
- Publication: arXiv preprint `2602.05340v1`, 5 February 2026; venue acceptance not established here.
- Source: [versioned primary text](https://arxiv.org/html/2602.05340v1).
- Focused reading, 2026-12-14: Sections 1.1 and 2.1–2.2, including Algorithm 1; later theorems, proofs and experiments not audited or reproduced.

## Existing method

Uses disagreement between normalized predicted cost vectors to guide sequential
label collection for downstream linear optimization. Importance weighting
supports the predictor update. Acquisition aligned with decisions rather than
raw prediction error is therefore explicit prior art.

## Transfer limits

This stochastic predict-then-optimize formulation does not by itself certify
a fixed numerical implementation or a live hardware guard. Its normalization
is not an automatic model for rounded accumulation. A transfer needs the actual
claim, uncertainty domain and acquisition service; fewer scalar observations
need not mean fewer native matrix packets.
