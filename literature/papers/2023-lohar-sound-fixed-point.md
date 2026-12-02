# Sound Mixed Fixed-Point Quantization of Neural Networks

- Citation key: `lohar2023soundfixedpoint`.
- Authors: Debasmita Lohar; Clothilde Jeangoudoux; Anastasia Volkova; Eva Darulova.
- Publication: ACM Transactions on Embedded Computing Systems22(5s), article136 (2023); EMSOFT2023, DOI10.1145/3609118.
- Sources: [author PDF](https://dlohar.github.io/papers/emsoft2023.pdf); [artifact](https://zenodo.org/records/8123416).
- Reviewed: 2026-12-02. **Full-text focused reading**, Sections3–3.3 and5.2 of the author manuscript. Artifact not executed.

## Mechanism and relevance

Aster selects mixed fixed-point formats offline using interval ranges, MILP constraints and conservative propagated-error bounds. It targets feed-forward regression/control networks with ReLU/linear operations. Dot products have a faithful-rounding implementation contract; their intermediate arithmetic is not silently discarded.

Evaluation includes generated code and commercial FPGA HLS cycle comparisons. This is stronger evidence than source-rounding MSE alone, but is not measured energy on the target accelerator.

## Transfer boundary

Error-constrained precision assignment and separate inherited/local errors are established. The solver prepares formats from a fixed network/input domain; it is not a lightweight live activation controller. Nonlinear generative blocks, current-input conditioning, finite stochastic rounding and a different accumulator need new analysis. No Aster benchmark was reproduced.
