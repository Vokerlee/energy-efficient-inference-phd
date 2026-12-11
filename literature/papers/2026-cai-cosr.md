# CoSR: Memory-Efficient FP8 Training for Multitask Reinforcement Learning

- Citation key: `cai2026cosr`.
- Authors: Yuliang Cai; Qiyang Zhou; Yuanjian Wu; Peng Wang; Liang Ding; Li Shen.
- Version: arXiv:2612.10972v1, 7 December 2026.
- Source: [primary text](https://arxiv.org/html/2612.10972v1).
- Reviewed: 2026-12-09. **Focused full-text reading**: Sections 3.2–3.3 and Appendix C.1–C.2. Reported training results not reproduced.

## Mechanism and boundary

Coordinates stochastic-rounding errors while preserving scalar marginals.
Current adjacent input/gradient correlations select shared or complementary
uniforms in fixed 2-by-2 weight blocks. The corresponding operator-risk
guarantee assumes fixed recorded operands and independence across blocks.
Adam moments use a separate update-aware coupling.

Appendix C explicitly derives Bernoulli covariance extrema and their weighted
error optimum. Generic shared randomness, covariance control or unchanged
scalar MSE with reduced operator error are therefore established mechanisms.

The inspected objective concerns training-state errors, not activation-code
agreement, whole K256-vector reuse or inference task quality. Those different
objectives require an explicit cost/error comparison; the application change
alone does not establish novelty. RNG, statistics, pairing and storage are
hardware costs rather than free consequences of scalar unbiasedness.

## Explicit activation-pair specialization

Rechecked 2026-12-11 against Appendix C.1–C.2. For a receiving matrix
`W` and activation column `x`, set the paper's recorded operand `X = W`
and rounded candidate `Z = x`. Its forward risk becomes
`E ||W (x_hat - x)||_2^2`. The paper permits singleton boundary blocks;
with one candidate column, its row pairs are activation-coordinate pairs.
The controlling correlation is `W[:, i]^T W[:, j]`.

Consequently, choosing common or complementary thresholds from that sign,
preserving marginals and minimizing pair output MSE, is already a
specialization of the stated result. Changing weights to activations alone
does not supply a new rounding algorithm.

Finite random-bit marginals can be analyzed around their own conditional
means; bias relative to the original activation remains separately payable.
The theorem does not automatically supply a tail certificate for dependent
errors, a whole-network guarantee, or a hardware-cost advantage. Reusing an
activation across output panels also requires the full receiving objective:
an optimal sign for one panel can increase another panel's error.
