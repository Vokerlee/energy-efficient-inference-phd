# SnaPEA: Predictive Early Activation for Reducing Computation in Deep Convolutional Neural Networks

- Citation key: `akhlaghi2018snapea`.
- Authors: Vahideh Akhlaghi; Amir Yazdanbakhsh; Kambiz Samadi; Rajesh K. Gupta; Hadi Esmaeilzadeh.
- Publication: ISCA 2018, pages 662–673; DOI `10.1109/ISCA.2018.00061`.
- Sources: [author manuscript](https://cseweb.ucsd.edu/~vakhlagh/ISCA18-SnaPEA.pdf); [official conference programme](https://iscaconf.org/isca2018/program.html).
- Reviewed: 2026-12-11. **Focused primary-text reading**, Sections II-A/B, V and VI-A; Section III example and beginning of IV. No complete optimizer/proof audit, figure inspection or numerical reproduction.

## Mechanism and evaluation

For nonnegative convolution inputs, the exact mode places positive weights
before negative weights. Once the partial sum becomes negative during the
negative-weight phase, the remaining computation cannot change its ReLU zero.
The predictive mode uses prepared thresholds and selected MAC counts, trading
accuracy for earlier termination. Each kernel has reordered weights and input
indices. Weight broadcasts feed several convolution-window lanes; terminated
lanes can remain idle until their peers finish.

Evaluation combines cycle simulation, synthesis-derived component costs and
memory models. The reported system savings are not fabricated-chip measurements.

## Comparison boundary

Reusing performed MACs for live decisions is established. Signed activations,
SiLU/GELU and fixed-array shared input order need separate arguments; a negative
unfinished sum alone is not a general certificate. Per-kernel indexed gathering
does not automatically preserve shared-LHS delivery across output columns.
Distinguish lane gating, released array issue slots and saved memory traffic.

Likewise, replacing an unfinished product by zero differs from choosing the
precision of its remaining nonzero contribution. That distinction identifies
a comparison question, not novelty. Prepared data/order and finite accumulation
semantics must accompany any transfer to another accelerator.
