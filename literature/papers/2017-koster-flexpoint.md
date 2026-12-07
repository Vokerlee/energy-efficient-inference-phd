# Flexpoint: An Adaptive Numerical Format for Efficient Training of Deep Neural Networks

- Citation key: `koster2017flexpoint`.
- Authors: Koster, Urs; others.
- Publication: NeurIPS, 2017.
- Source: [paper](https://arxiv.org/abs/1711.02213v2); [full text reviewed](https://arxiv.org/pdf/1711.02213v2).
- Reviewed: 2026-11-08; refreshed 2026-12-07. Status: **full-text focused reading**.
- Reading focus: Autoflex initialization, bounded history, and exponent prediction.
- Evidence: Numerical-format algorithm with simulated training experiments.

## What it establishes

Autoflex predicts shared exponents from a bounded history of observed maxima and includes initialization/recovery behavior.

## Relevance to our goals

Historical evidence that range prediction and headroom management already exist.

## Limits and transfer conditions

Training tensors evolve differently from inference streams. Its numerical results do not validate our causal inference policy or physical controller cost.

## Early output exponents and retained statistics are existing prior art

Focused refresh of the [proceedings version, §§3.2–3.5](https://proceedings.neurips.cc/paper_files/paper/2017/file/a0160709701140704575d499c997b6ca-Paper.pdf)
confirms an explicit requirement to choose output exponents before computation,
so high-precision output retention is avoided. Autoflex gathers extrema after
each operation for later predictions, with bounded histories, initialization
retries and overflow recovery. Statistics are tracked separately for different
uses even when mantissa storage is shared. Thus early exponent selection or
post-write statistics for later use is not new by itself.

Its history-based training predictor depends on slowly changing ranges; it
is not a deterministic current-input bound for every K-tiled inference update.
Conversely, using a conservative bound alone does not establish a useful new
controller: include state metadata, commit timing, underflow, recovery and
ordinary FP16 as a simpler control. Training simulation was not reproduced.
