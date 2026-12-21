# Diffusers: Wan attention topology and numeric readers

- Citation key: `diffusers2025wanattention`.
- Authors: Hugging Face Diffusers contributors.
- Type: implementation source, release tag `v0.35.1`.
- Sources: [projection and attention processor](https://github.com/huggingface/diffusers/blob/v0.35.1/src/diffusers/models/transformers/transformer_wan.py#L34-L141), [Wan attention definitions](https://github.com/huggingface/diffusers/blob/v0.35.1/src/diffusers/models/transformers/transformer_wan.py#L153-L205), [block modulation and residual](https://github.com/huggingface/diffusers/blob/v0.35.1/src/diffusers/models/transformers/transformer_wan.py#L406-L444).
- Scope checked: self-attention path, optional projection fusion, query/key normalization and block residual. No kernel or video generation executed.

The three projections include biases, and query and key
pass through RMSNorm before reshape and rotary embedding.
Value is supplied directly to the attention weighted sum.
The block first modulates its normalized input with a
scale and shift and subsequently adds a gated attention
output to the residual. These paths make the site a
concrete negative control for unconditional common-scale
elision. The [recipient comparison](../../research/program/COMPOSITION.md#which-scale-information-attention-still-observes)
describes the conditions and distinguishes a proof for
an alternative lowered path from a claim about this
unmodified implementation.
