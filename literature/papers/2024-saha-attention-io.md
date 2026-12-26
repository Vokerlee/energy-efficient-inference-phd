# The I/O Complexity of Attention, or How Optimal is Flash Attention?

- Citation key: `saha2024attentionio`.
- Authors: Barna Saha and Christopher Ye.
- [Source](https://arxiv.org/pdf/2402.07443v1#page=14). Focused reading on 2026-12-26, arXiv 2402.07443v1, abstract and Section 4.2, Definitions 4.2–4.3.

## Role in the communication comparison

The model prices transfers across a cache hierarchy. The auxiliary matrix-entry compression problem gives the encoder both score operands and asks for a prescribed number of product entries. A lower bound on exchange when only the normalized weighted sum is observed needs to address private placement and the possibility of avoiding these entries.
