# CUTLASS4.8.0: block-scaled operands and scale layout

- Citation key: `nvidia2026cutlassscales`.
- Organization: NVIDIA; CUTLASS4.8.0 documentation.
- Sources: [block-scaled GEMM tutorial](https://docs.nvidia.com/cutlass/4.8.0/media/docs/operators/tutorials/006_block_scaled_gemm.html), [ScaleSwizzleMode API](https://docs.nvidia.com/cutlass/4.8.0/media/docs/operators/api_reference/arguments.html).
- **Focused primary reading:** tutorial Steps1–3 and ScaleSwizzleMode,2026-12-06. No kernel reproduced.

## Existing producer/consumer format contract

The logical operand consists of separate code and scale tensors. Blackwell
block-scaled instructions consume a prescribed scale layout. The documented
Swizzle32x4x4 arrangement pads scale storage to128 outer rows and four inner
scale columns; the API exposes the resulting allocation size.

The API validates contiguity and element count, not the semantic arrangement.
The producer, commonly a quantizer, must write the declared order. The tutorial
explicitly permits producing the swizzled layout during quantization or an
earlier kernel. Thus fused live quantization and swizzled scale production are
already relevant comparators, not a generic new contribution.

This documented layout is not our proposed128-bank/16-bit SRAM mapping. Any
transfer requires explicit bank ports, producer order, tail padding, metadata
readiness and routing costs. Merely tagging a buffer with a swizzle does not
perform the conversion or establish energy savings.
