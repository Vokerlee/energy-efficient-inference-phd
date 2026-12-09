# Optimal Dynamic Bit Assignment in Noise-free Quantized Linear Control Systems

- Citation key: `ling2005dynamicbits`.
- Authors: Qiang Ling; Michael D. Lemmon.
- Publication/version: 2005 author manuscript; conference metadata not independently verified.
- Source: [primary text](https://academicweb.nd.edu/~lemmon/publications/2005/qling_cdc05.pdf).
- Reviewed: 2026-12-09. Focused primary reading: Sections III–IV and Algorithm 3.1; complete optimality proof not independently audited.

## Mechanism and comparison boundary

Propagates rectangular uncertainty sets through a noise-free linear plant
and allocates a fixed per-step total of quantization bits between state
coordinates. The algorithm repeatedly assigns a bit to the largest propagated
uncertainty. The stated optimality concerns summed squared quantization error
under the paper's diagonal-system assumptions.

Dynamic bit allocation driven by propagated uncertainty is thus established
prior work, not a new inference principle. This control setting differs from
storing a matrix state with adaptive scales, independently centered rounding
and fixed future neural readouts. Those differences require an explicit useful
algorithm and cost comparison, not a new-application novelty claim. No experiment
or optimality result was reproduced.
