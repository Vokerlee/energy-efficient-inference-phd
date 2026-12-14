# EPOC: Exact Parallel Online Clustering

- Citation key: `moustafa2026epoc`.
- Author: Samir Moustafa.
- Version: arXiv2612.09859v1,6December2026; manuscript reports KDD2027 acceptance.
- Source: [primary manuscript](https://arxiv.org/html/2612.09859v1).
- Reviewed:13December2026. Focused Sections4.4–4.7, AppendixA.5/A.11 and discussion of verification overhead; remaining proofs, code and experiments not audited.

## Mechanism and comparison boundary

Frozen-state parallel assignments are followed by prefix-state reconstruction,
verification and repair of the earliest mismatch. Drift and decision margins
can avoid some verification. GEMM speculation receives an explicit rounding
allowance. This is relevant prior for accelerating computations whose numerical
outputs affect subsequent discrete choices.

The paper distinguishes replay with identical arithmetic from a GEMM/closed-form
variant whose reconstructed arithmetic can differ. The former's bit identity
is configuration-specific; the latter's verified labels do not imply identical
native states. Its drift-bound inflation is described as an engineering margin,
with conservativeness still required. Adversarial repairs can remove speedup.

Thus speculate–verify–repair, margin certificates and exact-trajectory recovery
are established comparators. A different adaptive numerical application still
needs its own finite-arithmetic, state and paid verification contracts. Reported
clustering performance is not evidence of neural-accelerator speed or energy.

## Reconstruction assumptions

Focused refresh, 14 December 2026: Sections 4.2–4.7 and A.5/A.11. Fixed-label
sufficient statistics enable reconstruction; only a verified prefix is trusted
after a mismatch. Replay and closed-form reconstruction have different finite
arithmetic contracts. This does not give a free compact summary of a rounded
EMA or of policy-dependent neural inputs. No code or experiment was reproduced.
