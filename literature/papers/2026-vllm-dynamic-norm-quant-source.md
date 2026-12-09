# vLLM: fused RMSNorm and dynamic token/group quantization

- Citation key: `vllm2026dynamicnormquant`.
- Author: vLLM contributors.
- Type: implementation source, revision `bafe5cc3e803601b490ea6090c52b9b1e4e53497`.
- Sources: [dynamic kernel](https://github.com/vllm-project/vllm/blob/bafe5cc3e803601b490ea6090c52b9b1e4e53497/csrc/quantization/fused_kernels/fused_layernorm_dynamic_per_token_quant.cu), [helpers](https://github.com/vllm-project/vllm/blob/bafe5cc3e803601b490ea6090c52b9b1e4e53497/csrc/quantization/fused_kernels/layernorm_utils.cuh), [fusion documentation](https://docs.vllm.ai/en/stable/design/fusions/).
- Reviewed: 2026-12-09. **Focused source reading**: RMS, live-scale and final-conversion call paths, scalar/vector helpers, dispatch constraints. Not compiled or benchmarked.

## Mechanism and boundary

The dynamic kernel invokes RMS reduction, live scale reduction and final
normalization/quantization. Helpers iterate input/weight values again rather
than writing a separate normalized output tensor. Paths support token and
64/128-value groups; dispatch and output-format constraints are explicit.
The static-scale kernel in `layernorm_quant_kernels.cu` is a different file;
reading it alone does not establish absence of dynamic quantization.

Intermediate casts and INT8 versus FP8 scale handling are deliberate parts
of the numerical contract. Source loops do not establish physical DRAM
transactions, cache hits, compiler retention, latency or chip energy. This is
an existing fused replay comparator, not evidence that every retained-row
implementation must replay or that a new summary necessarily beats it.
