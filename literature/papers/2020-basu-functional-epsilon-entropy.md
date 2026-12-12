# Functional Epsilon Entropy

- Citation key: `basu2020functionalepsilon`.
- Authors: Sourya Basu; Daewon Seo; Lav R. Varshney.
- Publication: Data Compression Conference, 2020, pp. 332–341; DOI 10.1109/DCC47342.2020.00041.
- Source inspected: [2019 preprint, version 1](https://arxiv.org/pdf/1910.08276v1).
- Reviewed: 2026-12-12. Focused Introduction, Section 2.2, Section 3 model/characteristic-hypergraph definition, and Section 4.2; coding constructions and full converse not audited or reproduced.

## Established apparatus and comparison boundary

An encoder describes a source so that a decoder, with correlated side
information, approximates a function. The characteristic hypergraph groups
inputs admitting a common reconstruction for every supported decoder context.
Pairwise comparison alone can lose this geometric information. The rate model
uses finite alphabets and independent repetitions with vanishing average
symbol-error probability, rather than a fixed-width, zero-failure runtime word.

Partially known consumers are also covered through approximation and Lipschitz
bounds. Neither consumer-aware compression nor grouping approximately
compatible inputs is a new principle. Transfer to finite arithmetic, paid
observations and physical recovery requires additional arguments. This reading
does not validate the proposed practical codes or establish hardware costs.
