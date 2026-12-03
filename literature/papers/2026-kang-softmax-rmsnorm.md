# Hardware-Oriented Approximations of Softmax and RMSNorm for Efficient Transformer Inference

- Citation key: `kang2026softmaxrmsnorm`.
- Authors: Yiwen Kang; Dong Wang.
- Publication: Micromachines 17(1), 84, 7 January 2026.
- Source: [publisher full text](https://www.mdpi.com/2072-666X/17/1/84).
- Reviewed: 2026-12-03. Status: **full-text focused reading**.
- Reading focus: Sections 4.3.1, 4.4, 5 and 6.1–6.4; equations (31), (33)–(36), Figure 6.

## Mechanism and evidence

Group-wise fixed-point inputs are aligned before square accumulation; reciprocal
root uses leading-one decomposition and two lookup tables. LLaMA2-7B software
and Alveo U55C evaluations accompany the pipeline description. RMS scale
invariance is used to discuss a restricted error direction.
Its 8-bit value plus 8-bit parameter also illustrates metadata overhead.

## Transfer limits

A fixed-point producer statistic is not automatically an FP32 squared mean.
Reusing it in a conservative budget requires its own encoding, alignment and
arithmetic error bounds. Approximate scale invariance does not establish
attenuation of arbitrary errors across residual branches or a runtime
precision-selection guarantee.
