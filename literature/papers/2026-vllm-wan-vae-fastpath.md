# vLLM-Omni: Wan VAE encoder and decoder fast paths

- Citation key: `vllm2026wanvaefastpath`.
- Author: vLLM-Omni contributors.
- Primary source: [author source](https://github.com/vllm-project/vllm-omni/blob/d896cbaeabed0b652b1b3ef9ff0aec8134afc858/docs/user_guide/diffusion/vae_fast_path.md).
- Evidence: official documentation, accessed2026-12-01; source snapshot d896cbaeabed0b652b1b3ef9ff0aec8134afc858. Focused reading of levels, validation and cache/input assembly; kernels not independently audited or executed.

## Strong fused baseline

The documented lossless path fuses causal input assembly, cache refresh,
normalization epilogues and other decoder copies. A channels-last path changes
convolution accumulation and has a different numerical contract. SiLU fusion
is enabled only after a toolkit-specific exhaustive dtype test. The encoder
can write normalization/SiLU results directly into assembled input and the
next two-frame cache while preserving intermediate rounding.

Consequently, a comparison against separate native padding, cache clones and
pointwise writes overstates the opportunity. Producer/cache fusion is already
implemented; compare compressed dynamic formats against the fused baseline.

## Boundary

The inspected documentation does not establish exact future INT6/7/8 rounding
from one compressed persistent representation. Nor do GPU/XPU benchmark gains
establish systolic-array cycles or energy. A bitwise contract is relative to
the specified layout, chunking and reference, not every execution order.
