# Optimizing Vulkan Dispatch Schedules for Real-Time U-Net Denoising

- Citation key: `sassie2026vulkandenoising`.
- Authors: Karl Sassie; Johannes Hanika; Lucas Alber; Reiner Dolp; Carsten Dachsbacher.
- Publication: Proceedings of the ACM on Computer Graphics and Interactive Techniques, 9(4), Article 53, 2026.
- Source: [publisher](https://doi.org/10.1145/3820016); [author PDF](https://publikationen.bibliothek.kit.edu/1000195383/185641879).
- Reviewed: 2026-12-01. Status: **full-text focused reading**.
- Reading focus: Sections 4–6, especially fused upsampling, layout selection and evaluation limits.

## Mechanism and relevance

Compiles U-Net operators into Vulkan cooperative-matrix kernels and chooses
fusion/layout configurations using profiling. Nearest2 convolution reads
original pixels through halved coordinates instead of storing an expanded
tensor. Concatenation can share convolution accumulation without a separate
concatenated allocation. This is a strong implicit-lowering baseline.

## Evidence and limits

Evaluates inference latency on several GPUs; its kernels favor NVIDIA and
transfer less successfully to some other devices. FP16 accumulation is a
deliberate arithmetic choice. No target-chip energy result or live INT
precision-selection mechanism is established. Removing nearest2 materialization
alone is therefore insufficient novelty for our producer-aware comparison.
