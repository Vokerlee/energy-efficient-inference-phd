# DASNet: Dynamic Activation Sparsity for Neural Network Efficiency Improvement

- Citation key: `yang2019dasnet`.
- Authors: Qing Yang; Jiachen Mao; Zuoguan Wang; Hai Li.
- Publication: author preprint1909.06964v1,2019.
- Source: [primary text](https://arxiv.org/html/1909.06964v1).
- Reviewed:2026-12-04; focused SectionsIII-A/B/C andIV-B/C/E.

## Mechanism and comparison boundary

DASNet applies current-input winner-take-all activation masks. Its FC discussion selects winners using cumulative squared activation energy. Convolution masks rank channel summaries, while their winner-rate preparation uses SVD on sampled training activations; the method includes finetuning and per-layer configuration. Online mask identities are genuinely dynamic even when rates are prepared. No extra learned mask parameters does not mean training-free deployment.

This is direct prior art for energy-ranked activation pruning, structured data reduction, explicit ranking-cost discussion and combination with8-bit quantization. The inspected deployment modifies MXNet/GEMM on an ARM phone. Its ranking-time fraction or mathematical MAC reduction does not establish a systolic array's cycles, bank traffic or energy.

Compare current statistics, prepared rates, quality recovery, ranking costs and the matrix axis affected. Channel masks alter the receiving reduction coordinates; bounded spatial-basis row omission preserves channel weights but pays inverse restoration. The paper does not by itself establish our integer fine-reference error ledger or per-packet mixed-width schedule. Those differences require practical evidence and further novelty checks; generic energy retention or pruning-plus-quantization is already covered.
