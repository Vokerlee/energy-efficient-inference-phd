# MobileNetV2 1.0 in timm and a fixed input for a projection test

- Citation key: `timmMobileTrace`. Implementation and data sources.
- [Definition](https://github.com/huggingface/pytorch-image-models/blob/3832dfe21084ead36484f368c172be48c8987038/timm/models/efficientnet.py#L600),
  [checkpoint](https://huggingface.co/timm/mobilenetv2_100.ra_in1k/tree/5afa12513b048c79b9147a5d210e9bdc50035481)
  and [input provenance](https://github.com/scikit-image/scikit-image/blob/a160f384523ac70173d069954b7084bee79fb68e/skimage/data/_fetchers.py#L355).
- Checked the stage definition, model card, pinned file metadata,
  preprocessing configuration and sample description on 26 December 2026.

## What the sources establish

The stage list specifies repetitions, strides and channel widths.
The implementation uses ReLU6 and batch normalization. The pinned
weights and one scikit-image sample permit a deterministic test of
a changed arithmetic path at the last pointwise projection.

The independent CPU calculation rounds the operand entering that
projection to BF16. The reported agreement concerns two programs
applied to the same operand. No comparison to an optimized timm
runtime, dataset accuracy or device service follows from the sample.
