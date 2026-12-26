# Network Coding for Computing: Cut-Set Bounds

- Citation key: `appuswamy2010tree`.
- Rathinakumar Appuswamy, Massimo Franceschetti, Nikhil Karamchandani
  and Kenneth Zeger.
- [Primary text](https://arxiv.org/pdf/0912.2820v3#page=8).
  Focused reading of Theorem 3.3 and its construction on 26 December 2026.

## Exact aggregation on a tree

For a single receiver with finite independent source alphabets,
a vertex in a multi-edge tree can combine incoming classes of
inputs equivalent on every remaining query. The child source
sets are disjoint, so replacing the classes one at a time
preserves the answer. This is the classical part of composing
responses over a tree.

Do not transfer the general cut bound to arbitrary networks.
See [Huang et al.](2017-huang-cut-correction.md) for the correction.
Uniform numerical approximation additionally needs control
over accumulated replacement error and the number of codes.
