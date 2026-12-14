# Trainium/Inferentia2 Architecture Guide for NKI: Vector and Memory Service

- Citation key: `aws2026neuroncore2vector`.
- AWS Neuron documentation, version 2.32.0; NeuronCore v2.
- [Primary versioned guide](https://awsdocs-neuron.readthedocs-hosted.com/en/v2.32.0/nki/guides/architecture/trainium_inferentia2_arch.html).
- Reviewed 14 December 2026: Vector Engine, GpSimd Engine, Data Movement and SBUF/PSUM access restrictions. Kernels and device measurements not reproduced.

## Concrete strong vector baseline and composition limits

VectorE has 128 parallel lanes and performs arithmetic in FP32, with input/output
casting. Partition layout and instruction shape affect service. GpSimdE is a
separate programmable engine.

VectorE/GpSimdE cannot access SBUF concurrently; VectorE/ScalarE cannot access
PSUM concurrently. Independent compute engines therefore do not imply arbitrary
memory-service overlap. This is useful evidence for a paid vector alternative,
not proof that any particular depthwise convolution uses that path.

Keep this generation separate from Trainium2/NeuronCore v3. Its lane counts,
cost guidance and memory ports do not specify another accelerator.
