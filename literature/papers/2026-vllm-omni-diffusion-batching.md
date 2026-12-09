# vLLM-Omni: Diffusion Continuous Batching

- Citation key: `vllmomni2026diffusionbatching`.
- Author: vLLM-Omni contributors.
- Type: official implementation design documentation, not a research paper.
- Version: file revision `e25c9682a7315d9ecccb9c17266f21f2a0b31f81`.
- Source: [pinned design](https://github.com/vllm-project/vllm-omni/blob/e25c9682a7315d9ecccb9c17266f21f2a0b31f81/docs/design/feature/diffusion_continuous_batching.md).
- Reviewed: 2026-12-09. **Focused documentation reading**, execution modes, compatibility, continuous batching and MixFusion. Runtime not executed.

## Mechanism and limits

Separates complete-request batching from step-wise execution. Compatible
requests can occupy different denoising steps; persistent state and outputs
remain request-specific. Shape, guidance, adapters and attention schedules
restrict admission. MixFusion introduces a separate packed heterogeneous-shape
contract with model capability and chunk-budget checks.

These are strong existing controls against treating dynamic diffusion batching
or tensor compatibility as new concepts. Documentation and supported-model
lists do not prove numerical identity after a different GEMM dispatch, nor
target-array traffic or energy. A proposed precision-aware scheduler must
compare its concrete policy, paid state, waiting and kernel behavior.
