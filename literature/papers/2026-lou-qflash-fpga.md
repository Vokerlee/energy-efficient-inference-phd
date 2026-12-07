# Co-optimized Quantization and Attention Fusion for Energy-Efficient FPGA Acceleration of Long-Input Transformer Encoders

- Citation key: `lou2026qflashfpga`.
- Authors: Wenqi Lou; Zihao Wang; Yunji Qin; Cheng Tang; Lei Gong; Chao Wang; Xianglan Chen; Xuehai Zhou.
- Publication: IEEE Transactions on Computers,2026; DOI10.1109/TC.2026.3740849.
- Sources: [publisher record](https://doi.org/10.1109/TC.2026.3740849); [author code](https://github.com/wzh0715/QFlash/tree/d5376b423bf2c2688823bf7a070e40a12faff5db).
- Reviewed2026-12-07: publisher abstract, Crossref metadata and focused pinned
  code inspection. Full paper, synthesis and model-quality results **not reproduced**.

## Mechanism and relevance

FPGA design combines fused attention, linear/GELU and residual/normalization
engines. Tiled online attention retains running maxima, denominators and output
state on chip. Power-of-two/logarithmic arithmetic replaces some general
products with shifts. This is hardware fusion prior art, not merely an offline
quantization algorithm without an implementation.

In the pinned `algorithm/config.py`, default weights/activations are8-bit.
`QAct.forward` in `algorithm/models/ptq/layers.py` updates observers under
`calibrate` and finalizes parameters under `last_calibrate`; ordinary quantized
execution uses the configured quantizer. Do not equate this preparation path
with autonomous live precision selection.

In `hardware/Attention/quant/src/attention_fused.cpp`, Q/K/V arrive encoded;
`qk_shift`, `s_shift` and `V_shift` are compile-time constants. `Tile_SM` updates
live maxima and rescales retained state; `CU_PV` uses logarithmic shifts. These
are online softmax state updates, not evidence that the hardware measures fresh
FP32 input ranges or chooses8/9-bit degrees.

## Comparison and verification boundary

Compare array/vector exchanges, prepared scale assumptions, integer accumulation
and retained-buffer traffic. Fixed-point fusion already exists in hardware;
a new contribution needs a specific useful dynamic rule and paid implementation.

The inspected attention test fixes V=0 and checks zero outputs. It tests that
invariant but cannot alone validate nonzero softmax probabilities or full-model
quality. No conclusion about the complete paper's verification follows.

This is distinct from [Oh et al.'s QFlash](2026-oh-qflash.md), a Triton GPU
implementation with current tensor-wide activation scales. Keep their results,
code revisions and meanings of online computation separate.
