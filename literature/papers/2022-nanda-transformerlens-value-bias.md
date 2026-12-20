# TransformerLens value-bias folding

- Citation key: `nanda2022transformerlens`.
- Project citation: Neel Nanda and Joseph Bloom, TransformerLens, 2022.
- Source/version: [TransformerLens v2.16.1 implementation](https://github.com/TransformerLensOrg/TransformerLens/blob/a634e5757cd2ae43add9beb492be7a2dfb443a30/transformer_lens/HookedTransformer.py#L1864), [API explanation](https://transformerlensorg.github.io/TransformerLens/generated/code/transformer_lens.weight_processing.html#transformer_lens.weight_processing.ProcessWeights.fold_value_biases).
- Reviewed: 2026-12-20. **Focused software-source reading**, value-bias transformation and its documented unit-row-mass assumption.

## Mechanism and relevance

TransformerLens removes the constant per-head bias of V and adds its
output-weight projection to the layer bias. If every attention row sums
to one, its weighted value bias is the same at every query. This gives
a direct precedent for placing a constant correction after the output
projection. The implementation changes the checkpoint state through
weight processing.

## Limits

The transformation uses a checkpoint constant. A center selected from
current activation statistics requires a runtime contraction with the
output weights. Bias availability, RHS reuse and finite casting are then
separate constraints. Attention normalized by a sum plus epsilon has
query-dependent mass and can leave a residual even when the center is
constant. The documented weight rewrite does not evaluate these timing
or precision conditions.
