# Photonic Ozaki multiplication with ABFT

- Citation key: `hirasawa2026photonicozakiabft`.
- Authors: Shoichi Hirasawa; Michihiro Koibuchi.
- Publication: Concurrency and Computation: Practice and Experience, 38(16), e70895; first published 10 August 2026.
- Source: [publisher text](https://onlinelibrary.wiley.com/doi/10.1002/cpe.70895).
- Reading: 2026-12-11, focused Sections 3.3–3.4 and 4.1–4.5; unreproduced.

## Mechanism and transfer boundary

Combines low-bit Ozaki slices with checksum augmentation and single-error
correction. The reference is noise-free Ozaki reconstruction, including its
chosen truncation, rather than an exact real product. Burst noise weakens recovery.

The performance model includes ADC latency and reuse assumptions but omits
weight reconfiguration. Discrete tiling and protection granularity matter.
Reported modeled overhead is not target-chip energy.

For our comparison, separately establish checksum-input representability,
finite accumulation and reconstruction costs. Correctly checking quantized
operands does not certify their approximation to original activations.
