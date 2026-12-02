# AWS Neuron: fused AdaLN, gated residual and FP8 quantization

- Citation key: `aws2026adalnquant`.
- Organization: Amazon Web Services, AWS Neuron.
- Type: official implementation documentation; version 2.34.0.
- Source: [versioned kernel reference](https://awsdocs-neuron.readthedocs-hosted.com/en/v2.34.0/vllm-omni-neuron/docs/model-dev/kernels/adaln-quant.html).
- Reviewed: 2026-12-02. Status: **focused official documentation reading**.
- Reading focus: Applies to, gated residual semantics, per-token loop, packed scale tail, interface and supported-mode restrictions. Implementation links were identified; kernels were not executed.

## Implementation contract and relevance

The Trainium2/3 reference fuses a gated residual add, normalization,
timestep-conditioned affine modulation and optional row FP8 encoding. A live
row maximum determines its scale; the consumer expects H FP8 values followed
by four scale bytes. The carried residual is stored separately as BF16 and
is never quantized by this interface. The gate product accumulates in FP32
before the carried-residual store. This is a concrete baseline for fusing
statistics, conversion and matrix-consumer packing.

## Comparison boundary

Quantization mode is an explicit caller choice, not a documented autonomous
quality-budget decision. The bridge supports none/row; MX is rejected despite
lower-level argument validation. Normalization precision, rounding order,
separate residual storage and scale bytes are part of the contract, not free
work. Fused-kernel availability does not establish our target's bank schedule,
latency or energy, nor guarantee integer-only photonic compatibility. A new
proposal must distinguish its decision rule from this existing fusion and
live range collection rather than claim those operations as new.
