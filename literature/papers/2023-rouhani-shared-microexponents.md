# With Shared Microexponents, A Little Shifting Goes a Long Way

- Citation key: `rouhani2023microexponents`.
- Authors: Bita Rouhani et al..
- Source: [2023 primary text](https://arxiv.org/html/2302.08007v1).
- Reading: primary §§II–V and TableIII on2026-12-07; metadata checked against v2; unreproduced.

## Mechanism and comparison boundary

MX uses fine shared exponents and an additional one-bit exponent for very small subblocks. Hardware sets both levels. The dot-product pipeline conditionally shifts partial reductions; this requires arithmetic support within the reduction, not merely a different input header. The paper compares synthesized dot-product hardware and packing, with end-to-end direct-cast and fine-tuned results including diffusion models.

Thus hardware-selected scales and calibration-free conversion are already established. Separate MX9 direct casting from lower-bit fine-tuning, and synthesized component costs from whole-device energy. Pair-level scales cannot be treated as one shared K256 integer scale without additional work or changed PEs. The article title was revised in v2; the focused technical reading used v1.
