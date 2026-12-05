# Sigmoid-Weighted Linear Units for Neural Network Function Approximation in Reinforcement Learning

- Citation key: `elfwing2017silu`.
- Authors: Stefan Elfwing; Eiji Uchibe; Kenji Doya.
- Version: arXiv:1702.03118v3, revised 2017-11-02.
- Source: [primary text](https://arxiv.org/html/1702.03118v3).
- Reviewed: 2026-12-05. Status: **full-text focused reading**.
- Reading focus: Section 2.2: SiLU definition and derivative; reinforcement-learning experiments not reproduced.

## Mechanism and comparison boundary

Defines SiLU as its input multiplied by a logistic sigmoid and discusses its
nonmonotone negative region. The source distinguishes SiLU from its derivative
activation dSiLU.

This definition is a primary reference for reasoning about values immediately
after SiLU, including inputs to convolution. A bound for the ideal function
does not justify the same bound after a gated multiplication, residual addition
or arbitrary hardware approximation. Calibration-free range reasoning, actual
packed codes, im2col padding and physical memory transfers remain separate
contracts; the reinforcement-learning evaluation does not measure them.
