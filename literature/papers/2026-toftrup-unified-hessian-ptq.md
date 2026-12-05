# A Unified Hessian-Guided Framework for Post-Training Quantization

- Citation key: `toftrup2026unifiedhessian`.
- Authors: Mads Toftrup; Marco Federici; Boris van Breugel; Paul Whatmough; Markus Nagel.
- Version: arXiv2610.40345v1,29October2026; no peer-review status inferred.
- [Metadata](https://arxiv.org/abs/2610.40345v1), [full text](https://arxiv.org/html/2610.40345v1).
- Reviewed:2026-12-05. **Full-text focused reading:** Sections2,3.1–3.2,3.6, calibration protocol and AppendicesB.2/C. Results not reproduced.

## Mechanism and comparison

An output-Fisher/Kronecker proxy guides joint transforms, weight ranges/rounding
and activation clipping. Runtime activation scales depend on current input;
the shared clipping factor is selected offline. Section3.6 searches candidates
on calibration data; AppendixB.2 specifies100 clipping candidates over32
sequences. AppendixC identifies limitations of shared average curvature.

This is direct precedent for downstream-sensitive joint quantization. It does
not establish a cheap live-block clipping controller, finite Winograd feeder
or hardware energy benefit. A concrete online mechanism still requires comparison;
generic sensitivity weighting or joint optimization is already covered.
