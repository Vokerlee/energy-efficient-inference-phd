# Activation Function Informed Quantization

- Citation key: `anonymous2026afiq`.
- Version reviewed: anonymous ICLR 2026 submission, forum `zxAPHZNFt8`; final publication status and author identity not verified.
- Sources: [primary forum](https://openreview.net/forum?id=zxAPHZNFt8); [indexed primary PDF](https://openreview.net/pdf/2630cb7eb675a294367868def0faabb63172a7ad.pdf); [published source](https://github.com/AFIQ-submission/afiq/tree/a00eccc16d005a052c9918b645732ff392bcb84d).
- Reviewed: 2026-12-11. **Manuscript: primary-indexed excerpts only**, abstract, Sections 3.2, 4 and 6.3–7. Direct PDF access returned a browser challenge. **Artifact: focused static source reading** at commit `a00eccc16d005a052c9918b645732ff392bcb84d` (25 September 2025): README, DeiT experiment script, DeiT/Swin MLP paths, LlamaMLP and the mixed-precision CUDA benchmark. No installation, compilation, model execution or numerical reproduction; complete manuscript/proofs and other model paths remain unaudited.

## Manuscript mechanism

Uses small negative-input activation derivatives to motivate selective
low-precision linear computation. The indexed abstract describes partial-product
sampling on one calibration example, with the selected channels reused for
subsequent inference. It describes ViT W4A4, LLM W8A8 and mixed-precision CUDA
execution. This is the manuscript claim; the inspected artifact below has a
different channel-selection behavior.

## Published source: current-input selection

The [DeiT MLP](https://github.com/AFIQ-submission/afiq/blob/a00eccc16d005a052c9918b645732ff392bcb84d/src/timm/timm/models/vision_transformer.py#L90-L230)
computes a shortened product from the first
`int(in_features * topk_percent) + 1` reduction coordinates. Despite the
`topk` name, this expression selects a contiguous prefix, not an importance
ranking in the inspected forward path. After adding bias, it counts positive
predictions across batch and token dimensions for each output channel and
selects channels whose count exceeds `out_features * threshold`.

The [experiment script](https://github.com/AFIQ-submission/afiq/blob/a00eccc16d005a052c9918b645732ff392bcb84d/src/deit/run_experiments.sh#L16-L21)
sets `cache_channel_selection=1`. However, the forward path stores the first
mask in `prev_fp_channels` and compares later masks against it for stability
logging; it still applies the **newly computed** mask to the output. The
[Swin MLP](https://github.com/AFIQ-submission/afiq/blob/a00eccc16d005a052c9918b645732ff392bcb84d/src/Swin-Transformer/models/swin_transformer.py#L127-L192)
and [LlamaMLP](https://github.com/AFIQ-submission/afiq/blob/a00eccc16d005a052c9918b645732ff392bcb84d/src/transformers-4.46.0m/src/transformers/models/llama/modeling_llama.py#L334-L409)
show the same distinction. Thus this artifact cannot be classified as having
only a frozen calibration mask. This does not establish how the manuscript's
reported tables were produced.

Decision granularity also matters: one mask is shared by the batch/token
cohort. Its positive count scales with that cohort, while the written
threshold scales with output width. Reproductions must retain these dimensions
or explicitly label a normalized variant; it is not a per-token positive
fraction as written. For example, with 128 output channels and threshold
0.1, a channel with ten positive predictions is below 12.8; duplicating the
same rows gives twenty and changes that decision. This is an analytical
consequence of the source expression, not a measured model failure or a
claim about the manuscript's intended normalization.

## Quality path and timed kernel are separate artifacts

The inspected MLP quality path computes both the full original product and
a full product of rounded, dequantized operands before selecting between
them with `torch.where`. Last-dimension absolute maxima determine the fake
quantization scales. The shortened predictor product, diagnostics, scale
reductions and both full products are present in this path; it does not
demonstrate computation avoided by a packed native mixed-precision operator.
In LlamaMLP the selected gate projection is then combined with the separate
up projection and passed to the down projection; the gate decision alone
does not quantify the error of that full block.

The [CUDA benchmark](https://github.com/AFIQ-submission/afiq/blob/a00eccc16d005a052c9918b645732ff392bcb84d/src/cutlass-4b/examples/mixed_precision_kernel_test/mixed_precision_kernel_test.cu#L229-L526)
creates separate random INT4 and FP16 operands with prescribed dimensions.
Its mixed timed region launches the two GEMMs sequentially and synchronizes;
its FP16 baseline launches one GEMM. Allocation, input initialization, host
transfers and GEMM initialization precede the timer. The inspected timed
region does not perform current-input prediction, channel packing, dynamic
quantization, output reassembly or activation evaluation. These timings
therefore describe the prescribed GEMM mix, not an integrated adaptive
model execution. No measured target-chip energy follows from them.

## Comparison boundary

Activation-dependent error attenuation is therefore explicit prior, including
compute-bound motivation. A derivative heuristic does not alone establish
an interval-wide nonlinear error bound. Compare live observations, calibrated
channel decisions, gated-product errors and physical grouping separately.
Current-input partial-product prediction is also present in the published
artifact and is an important comparator, even though its quality and kernel
paths are separate. A frozen calibration mask and the artifact's live mask
are distinct controls; neither should silently stand in for the other.

For fixed arrays, separately price predictor K-slices, retained raw inputs,
scales, legal output-panel cohorts, packing, repeated argument delivery and
fallback. Compare any proposed receiving-error controller with the same
finite arithmetic, observer work and final-quality contract. The excerpts
and inspected paths do not establish a certified current-row controller or
its absence from every unexamined section. No speed or quality result was
reproduced; identifying an integration gap does not by itself establish a
new algorithm or close hardware research on the published mechanism.
