# MaskPE: One Mask, Two Roles: Weight Placement and MAC Gating in Systolic Arrays

- Citation key: `shih2026maskpe`.
- Authors: Shu-Lin Shih; Chandra Sekhar Mummidi; Aamir Gujral Elhaissouni; Sandip Kundu.
- Publication: arXiv2611.26432v1, submitted2026-11-19; preprint.
- Source: [author full text](https://arxiv.org/html/2611.26432v1).
- Reviewed:2026-12-02. Full-text focused reading, SectionsIII–V, especially banked delivery, fixed-position execution and energy methodology.

## Mechanism and comparison boundary

A positional bitmap reconstructs compressed nonzero weights during preload
and gates zero-weight product registers during execution. Per-column queues,
bank arbitration and overlapped preparation retain the conventional
weight-stationary schedule and original processing-element positions.

This is concrete prior hardware for compressed residency plus activity control.
Keeping operands compressed until the array boundary, or sharing metadata
between delivery and gating, cannot alone establish a new contribution.

The evaluation uses32x32 INT8/INT32 arrays, pruned Llama projections and sampled
tiles. Reported12.5–14.4% savings combine post-clock-tree logic estimates and
modeled weight-memory energy; common activation and accumulator memories are
excluded. It is not whole-accelerator measured energy or an inference quality
result for unchanged dense weights.

Weight delivery uses eight shared read banks; it does not establish that
arbitrary per-K output-column permutations have a free result-address path.
Gating retains forwarding and scheduled cycles, separating energy reduction
from multiplication-count or latency reduction.
