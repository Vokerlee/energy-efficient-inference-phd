# GCResNet-50t additive global context in timm

- Citation key: `timm2026gccontext`.
- Primary implementation by the timm contributors at [revision 3832dfe21084](https://github.com/huggingface/pytorch-image-models/tree/3832dfe21084ead36484f368c172be48c8987038).
- [Model card](https://huggingface.co/timm/gcresnet50t.ra2_in1k/tree/3a3174c6ed09834f7957c1650aa441741bcc845a). Code and configuration inspected 2026-12-26.

## Which graph is actually present?

The [configuration](https://github.com/huggingface/pytorch-image-models/blob/3832dfe21084ead36484f368c172be48c8987038/timm/models/byobnet.py#L2127-L2138)
chooses the additive variant through
[the attention factory](https://github.com/huggingface/pytorch-image-models/blob/3832dfe21084ead36484f368c172be48c8987038/timm/layers/create_attn.py).
The [bottleneck](https://github.com/huggingface/pytorch-image-models/blob/3832dfe21084ead36484f368c172be48c8987038/timm/models/byobnet.py#L423-L509)
places it on the middle channels before expansion.
The [context module](https://github.com/huggingface/pytorch-image-models/blob/3832dfe21084ead36484f368c172be48c8987038/timm/layers/global_context.py)
computes one spatial softmax and multiplies the input by its column
of probabilities. The [projection](https://github.com/huggingface/pytorch-image-models/blob/3832dfe21084ead36484f368c172be48c8987038/timm/layers/mlp.py#L215-L247)
applies a channel reduction, [normalization](https://github.com/huggingface/pytorch-image-models/blob/3832dfe21084ead36484f368c172be48c8987038/timm/layers/norm.py#L113-L135),
activation and expansion before adding the result to every site.

This is an opportunity to test a complete nonlinear receiver on
the actual source coordinates. Reading only the projected vector
would miss the effect of normalization and inactive outputs. The
implementation alone does not establish a communication lower bound.
