# Rethinking Post-Training Quantization for Large Vision-Language Models

- Citation key `kang2026tokenanchored`.
- Minchan Kang, Kyeonghye Park, Seoyoung Cho, Junhee Lee, Daeshik Kim and Yucheol Cho.
- [Preprint](https://arxiv.org/abs/2611.32096v1), 24 November 2026. [Primary text](https://arxiv.org/html/2611.32096v1). Read 25 December 2026.
- Scope. Activation preparation, equations 6–7 and Appendix A.3, equations S3–S4 and the reconstruction formula. No model or kernel reproduction.

## The relevant dependence

For transformed activations the group peak divided by the positive
code limit gives a provisional group scale. The largest such scale
across a token, divided by eight and rounded upward to FP16, gives
the token anchor. Each group uses a ceiling ratio to that anchor,
clipped to integers 1 through 8. The activation codes are computed
using the resulting product. Scale factors are therefore live even
with the weight representation already fixed.

The reported decode kernel combines group contributions using
integer corrections, including terms for the weight offsets, before
the final common scaling. Its preparation includes a Hadamard
transformation. [VS-Quant](2021-dai-vs-quant.md) also distinguishes
local and shared scales. [Scale search](2026-gupta-scale-search.md)
gives a separate baseline for the quality of current source codes.

## Comparison boundary

The last group can still change the anchor and hence the rounded
codes of the first group. A streaming implementation might reread
the source, keep it, or carry a sufficient summary. The formula
alone establishes no lower bound on any particular deployed kernel.
To isolate ordering, fix the transformed input, number of groups,
scales, peak convention and integer range, then compare the state
at one arrival boundary. An implementation with a different scale
law must also report the change in output quality.
