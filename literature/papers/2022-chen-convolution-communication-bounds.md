# Communication Bounds for Convolutional Neural Networks

- Citation key: `chen2022convolutionbounds`.
- Anthony Chen; James Demmel; Grace Dinh; Mason Haberle; Olga Holtz.
- PASC 2022, article 1, 1–10;
  [DOI](https://doi.org/10.1145/3539781.3539784).
- Reviewed [arXiv v1](https://arxiv.org/html/2204.08279v1), 18 April 2022:
  Section 2 model/Theorem 2.1/HBL setup, Section 3.1 opening/Lemma 3.1 and
  Lemma 3.4 closing optimization, Sections 3.2 and 5. Complete HBL/application
  proofs, parallel results and experiments were not independently validated.

## Strong existing precision and memory comparator

Fixed input, filter and output word lengths enter communication bounds for a
specified seven-loop direct-convolution computation. Order-independent updates
and ideal cache access define the theoretical model. Blocking is constructed
through constrained optimization. The GEMMINI application already accounts for
shared input/filter scratchpad, separate wider accumulators, double buffering
and integral tiles; communication and cycles remain distinct reported measures.

Thus precision-aware I/O analysis and this memory separation are established.
The theorem requires its update computation; it is not automatically a lower
bound for every algebraic convolution algorithm. A lower bound may transfer
to a restricted legal schedule class, while an attaining construction still
needs the chosen native arithmetic and interface. The reviewed scope does not
establish a causal runtime range-controller or a general numerical-quality rule.
