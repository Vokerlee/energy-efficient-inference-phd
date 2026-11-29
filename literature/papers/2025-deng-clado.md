# Mixed-Precision Quantization for Deep Vision Models with Integer Quadratic Programming

- Citation key: `deng2025clado`.
- Authors: Zihao Deng; Sayeh Sharify; Xin Wang; Michael Orshansky.
- Publication: DAC 2025; arXiv:2307.05657v2, 2025-04-08.
- Source: [paper](https://arxiv.org/abs/2307.05657v2); [reviewed full text](https://arxiv.org/html/2307.05657v2).
- Reviewed: 2026-11-30. Status: **full-text focused reading**.
- Reading focus: §§3–4.2, equations 5–13 and Algorithm 1.
- Version note: v1 was titled *Mixed-Precision Quantization with Cross-Layer Dependencies*; CLADO denotes the same work, not a second source.

## Contribution and relevance

CLADO estimates individual and pairwise weight-quantization sensitivities by
forward loss evaluations on a small sample set. A quadratic proxy retains
cross-layer terms rather than summing isolated layer costs. It applies a PSD
approximation and solves an integer quadratic program under a model-size
constraint. CNN and vision-transformer evaluations make this a direct
comparator for offline precision assignment, beyond language models.

## Comparison boundary

Interaction-aware allocation and cancellation between quantization errors are
established ideas. The reported measurement count grows quadratically in
layers times precision options. Its Taylor/stationarity approximation and
finite sensitivity sample are not a universal accuracy certificate.

Prepared weight bitwidth assignment differs from a cheap hardware observer
selecting current activation formats. Replacing model bytes with an energy
objective also requires a hardware cost model, legal schedules and validation;
the optimizer alone does not supply them. Results were not reproduced here.
