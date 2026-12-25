# MCUNetV2: Memory-Efficient Patch-based Inference for Tiny Deep Learning

- Citation key: `lin2021mcunetv2`.
- Ji Lin, Wei-Ming Chen, Han Cai, Chuang Gan and Song Han. NeurIPS (2021).
- [Reviewed version](https://arxiv.org/abs/2110.15352v2).
- Reading scope: Abstract and introduction on pp. 1–2, including the discussion of Figure 3(b).

## A software alternative to a larger buffer

Patch scheduling lowers peak activation memory. Overlapping
receptive fields cause repeated work. Moving receptive field growth
to other stages changes this trade-off, illustrating the additional
freedom available when the network can be redesigned.

Keep the trained graph fixed when testing whether a particular
hardware resource is necessary. A compiler can still tile, reread
or recompute a boundary. Count the lifetime of the source and how
often the boundary is regenerated before claiming a gain over this
alternative. A count of extra input visits alone does not include
the preceding subgraph.
