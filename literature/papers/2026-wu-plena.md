# Combating the Memory Walls: Optimization Pathways for Long-Context Agentic LLM Inference

- Citation key: `wu2026plena`.
- Authors: Haoran Wu; Can Xiao; Jiayi Nie; Xuan Guo; Binglei Lou; Jeffrey T. H. Wong; Zhiwen Mo; Cheng Zhang; Przemyslaw Foryś; Chengyang Ai; Timi Adeniran; Wayne Luk; Hongxiang Fan; Jianyi Cheng; Timothy M. Jones; Rika Antonova; Robert Mullins; Aaron Zhao.
- Source/version: [ISCA 2026 author copy](https://www.cl.cam.ac.uk/~tmj32/papers/docs/wu26-isca.pdf).
- Reviewed: 2026-12-20. **Full-text focused reading**, Sections III-A/B/D/E and V-A.

## Mechanism and relevance

PLENA uses a flattened output-stationary array. Its FlashAttention mapping
partitions the matrix engine into smaller cores that work across heads in
parallel. Low-precision weights and KV data enter matrix SRAM. A separate
vector store holds floating-point activations. Transposed loading is an
explicit part of the matrix memory design.

The partitioned cores are a hardware comparator for mapping several small
head products onto a single interface. Match query bandwidth, accumulation
and output traffic when comparing them with a block-diagonal packet or a
partition of the result columns. Head packing and hardware partitioning
already have published precedents.

## Evidence and limits

The evaluation combines RTL synthesis with long-context decoder-model
experiments and token-usage traces. The author implementation, reimplemented
baselines and commercial platforms have distinct measurement scopes.
The targeted reading establishes the mapping of multiple heads and the
memory contract. It does not evaluate SANA's linear-attention quotient,
where a single extra denominator output can prevent an otherwise exact fit
of four 32-column heads in a 128-column packet.
