# UCNN: Exploiting Computational Reuse in Deep Neural Networks via Weight Repetition

- Citation key: `hegde2018ucnn`.
- Authors: Kartik Hegde; Jiyong Yu; Rohit Agrawal; Mengjia Yan; Michael Pellauer; Christopher W. Fletcher.
- Source: [primary record](https://arxiv.org/html/1804.06508v1).
- Reviewed:2026-12-08. Primary full text, focused reading of §§III–IV and VI; arXiv:1804.06508v1.

## Mechanism and comparison boundary

Factors dot products around repeated weights and shares activation groups across filters. Prepared indirection tables encode grouping; an output-stationary dataflow and spatial vectorization amortize their accesses. Input sums have bounded group sizes to control multiplier-width growth.

This is implemented architectural prior for nonzero repetition, not merely zero skipping. The evaluation uses a cycle/energy model and synthesized PEs; its results are not measurements of another array. Table storage, indirect reads, banks and partial sums belong in comparisons. Prepared weight grouping differs from detecting a current activation-vector relation; this distinction alone does not establish a new mechanism.
