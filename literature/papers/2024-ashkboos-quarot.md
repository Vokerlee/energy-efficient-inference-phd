# QuaRot: Outlier-Free 4-Bit Inference in Rotated LLMs

- Citation key: `ashkboos2024quarot`.
- Authors: Saleh Ashkboos; Amirkeivan Mohtashami; Maximilian L. Croci; Bo Li; Pashmina Cameron; Martin Jaggi; Dan Alistarh; Torsten Hoefler; James Hensman.
- Publication: NeurIPS2024.
- Source: [primary proceedings PDF](https://proceedings.neurips.cc/paper_files/paper/2024/file/b5b939436789f76f08b9d0da5e81af7c-Paper-Conference.pdf).
- Reviewed:2026-12-04. Status: **full-text focused reading**, Sections3.4–4 and activation/weight preparation distinctions; no reproduction.

## Mechanism and relevance

Orthogonal changes of basis preserve pure RMS normalization. QuaRot absorbs diagonal gains into adjacent weights and fuses compatible rotations; remaining online Hadamard transforms support live activation quantization. Prepared weight transformations, weight quantization and runtime activation handling are distinct stages.

## Transfer limits

Normalization equivariance and moving transforms across compatible graph operations are established principles. Feature-axis RMS normalization differs from spatial-axis global response normalization: the transformed axis, diagonal gain and constant bias must be checked explicitly. Real-arithmetic invariance is not bit identity after rounding, compression or nonlinear operations. Reported GPU execution does not price another accelerator's source buffers, ports or energy. A runtime compression/control contribution needs more than restating the invariant.
