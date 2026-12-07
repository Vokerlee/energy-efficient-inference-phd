# Transitive Array: An Efficient GEMM Accelerator with Result Reuse

- Citation key: `guo2025transitivearray`.
- Authors: Cong Guo; Chiyue Wei; Jiaming Tang; Bowen Duan; Song Han; Hai Li; Yiran Chen.
- Publication: ISCA 2025, pp. 990–1004; DOI `10.1145/3695053.3731043`.
- Source: [primary author text, v1](https://arxiv.org/html/2504.16339v1); [published record](https://doi.org/10.1145/3695053.3731043).
- Reviewed: 2026-12-07. **Full-text focused reading**, Sections 3.2–3.4, 4 and 5.8. No implementation or measurements reproduced.

## Mechanism and comparison boundary

Represents binary operand patterns through a Hasse graph, reusing predecessor
partial sums and accumulating the remaining terms. Scoreboards schedule
dependencies and balance parallel lanes. Static information is prepared
offline; a hardware dynamic scoreboard constructs information for current
sub-tiles. Online activation-dependent execution is therefore already hardware
prior, not an unimplemented software idea.

Prefix buffers, accumulation arrays, interconnect and bookkeeping are explicit
architectural costs. Its multiplication-free engine differs from adding a
correction path beside an existing systolic array. The reference recurrence,
dynamic matching and scheduling alone do not establish a new contribution.

Transfer the distinction between static preparation and live construction,
and compare dependency depth, retained partial sums and complete data movement.
Published accelerator gains are not evidence for the energy or throughput of
our different array, precision split or image/video workloads.
