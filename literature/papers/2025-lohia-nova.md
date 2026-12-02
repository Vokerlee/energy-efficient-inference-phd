# NOVA: Discovering Well-Conditioned Winograd Transforms through Numerical Optimization of Vandermonde Arithmetic

- Citation key: `lohia2025nova`.
- Author: Jayant Lohia.
- Publication: arXiv:2512.18453v1, 2025; preprint.
- Source: [primary manuscript](https://arxiv.org/html/2512.18453v1).
- Reviewed: 2026-12-02. Focused full-text reading, Sections 3, 4.2–4.3, 4.7–4.8 and 6; results not reproduced.

## Mechanism and comparison boundary

Searches interpolation points offline, rationalizes candidates and checks
convolution identities symbolically. Reports model-independent alternatives,
including dyadic points for F(4,3). Changing the transform family without
activation calibration is therefore an existing approach.

The paper distinguishes conditioning, coefficient representability and
quantization granularity. Its own limitations acknowledge that a condition
number does not determine actual inference error. Verify each identity and
compare identical quantization groups, rounding and output regions before
using the reported points as numerical controls.

Reported latency concerns a PyTorch implementation, not production kernels
or whole-network acceleration. Equal elementwise-product counts do not prove
equal constant-transform hardware, intermediate width, coefficient storage
or energy. Reported classification improvements are unreplicated author
claims and do not establish generative-model quality.

Prepared point selection differs from a current-input controller; that
distinction alone establishes neither novelty nor practical value.
