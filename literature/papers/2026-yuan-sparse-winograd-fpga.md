# A large-tile sparse Winograd convolutional neural network accelerator efficiently deployed on a reconfigurable FPGA platform

- Citation key: `yuan2026sparsewinograd`.
- Authors: Haiying Yuan; Xu Wang; Lei Liu; Shitong Huang; Zhaokun Meng.
- Publication: The Journal of Supercomputing 82, article 615; 10 August 2026.
- Source: [publisher](https://doi.org/10.1007/s11227-026-08759-0).
- Reviewed: 2026-12-06. Status: **public abstract, Algorithms 1–2 and Figure 4; full subscription text unread**.

## Mechanism and comparison boundary

Transformed activation/weight masks drive nonzero-pair matching and queues.
Algorithm 1 nests output-channel tiles, spatial tiles and input-channel groups.
Algorithm 2 and Figure 4 expose a pairwise scoreboard and permutation into task
ports. Thus dynamic unstructured Winograd matching and load distribution are
hardware precedents, beyond merely prepared weight sparsity.

Compare mask generation, routing, queues and weight access with whole-vector
gating on a fixed dense array. Input-dependent lane compaction cannot assume
unchanged weight-stationary reuse. Detailed quantization, circuit costs and
unpruned modern-generator behavior remain unread and unreproduced.
