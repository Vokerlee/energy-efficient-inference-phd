# TR-ABFT: Tile-Resilient Fault Detection for Neural Processing Units

- Citation key: `hua2026trabft`.
- Authors: Yang Hua; Yunhong Bai; Bo Wang; Wei Zhuang; Yuanfu Zhao.
- Publication: Electronics 15(12), 2715, 19 June 2026.
- Source: [publisher text](https://www.mdpi.com/2079-9292/15/12/2715).
- Reading: 2026-12-11, focused Sections 3.1–3.3, 4.1–4.3 and 5.2; unreproduced.

## Mechanism and transfer boundary

Prepared weight checksums use two-byte decomposition or centered modulo-239
codes. Check work occupies idle output channels or separate scheduled tiles
on the original INT8 array. Thus checksum encoding, spare-lane reuse and
topology-preserving checking already have direct hardware prior.

Reported network costs aggregate operator schedules; they are not full-network
execution or energy measurements. Integer-domain checks precede nonlinear
postprocessing. Detection assumptions do not establish activation-quantization
quality.

Validate the finite domains of signed decomposition and modular reduction
before transfer. Nominal INT32 outputs alone do not prove every checksum,
shift, reconstructed sum or reduction fits its stated representation.
