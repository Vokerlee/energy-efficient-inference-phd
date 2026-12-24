# Asymmetric Zero-Error Distributed Function Compression: A Set-Theoretic Approach

- Citation key `zhang2026asymmetric`.
- Ruze Zhang, Jihang Yang and Xuan Guang. [Preprint v1, 10 December 2026](https://arxiv.org/abs/2612.16398v1) · [PDF](https://arxiv.org/pdf/2612.16398v1).
- Reading scope. Two-encoder model, multiplicative covering result in Theorem 1, partition bounds in Theorem 2 and finite compression relation in Theorem 3. No claim about later versions.

## Strong comparison

The early encoder can observe one source. The second can observe both. For independent legal pairs, fixing an early symbol leaves a set of possible required decisions. Grouping early symbols into classes whose union of outputs fits the later message is an existing set-family formulation. The product bounds already address coding many independent instances jointly. The special case with an unrestricted early and late path must be compared to this model.

## Which constraint changes the problem?

The [bank routing result](../../notes/core/when-a-quantized-branch-needs-a-side-path.tex) requires one late word per lane and restricts which early channels each auxiliary bank can inspect. Each auxiliary word must also retain an independent payload. High occupancy of each local word forces a projection condition for all lanes in a shared class. In the balanced case this turns into integral routing. The mixed threshold and parity example separately allows a joint late encoder, using an explicit square-root expansion bound and integer rounding. Its two unrestricted encoders are a specialization of the model above.
