# Ascend CANN: AdaLayerNorm with dynamic quantization

- Citation key: `ascend2026adalayernormquant`.
- Organization: Huawei Ascend.
- Type: official operator API documentation, CANN Community Edition 910.
- Source: [aclnnAdaLayerNormQuant](https://www.hiascend.com/document/detail/en/CANNCommunityEdition/910/API/aolapi/context/ops-nn/aclnnAdaLayerNormQuant.md).
- Reviewed: 2026-12-09. **Focused API reading**: formulas, products, signatures and constraints. The linked implementation was inaccessible; no kernel executed.

## Established mechanism

The operator combines LayerNorm's optional learned affine parameters with
adaptive scale/shift, optional smoothing, and a live row-maximum quantizer.
The API returns per-row FP32 scales. Quantization mode is dynamic; supported
output types depend on product, with INT8 on Atlas A2/A3 and additional
floating formats on specified newer products.

## Comparison limits

Existing fusion and current-data range collection are direct comparators.
The API does not expose an autonomous quality-budget/precision policy or the
internal traversal, retention and buffer schedule. Its two-phase API means
workspace/executor preparation followed by execution, not two tensor passes.
No memory-traffic, cycle or energy result follows from this interface alone.
