# AirWino: Optimized Winograd Convolution for Accelerating CNN Inference on ARMv8 Processors

- Citation key: `gui2026airwino`.
- Authors: Haoyuan Gui; Xiaoyu Zhang; Yifan Zhang; Ximeng Fu; Shiqi Sun; Leisheng Li; Huiyuan Li.
- Publication: AAAI2026; DOI10.1609/aaai.v40i26.39288.
- Primary sources: [publisher PDF](https://ojs.aaai.org/index.php/AAAI/article/download/39288/43249), [conference presentation record](https://underline.io/lecture/141327-airwino-optimized-winograd-convolution-for-accelerating-cnn-inference-on-armv8-processors).
- Reviewed:2026-12-02. **Indexed publisher abstract/excerpts and conference metadata only**. Direct publisher/PDF retrieval returned an access-denied page/HTTP403; full method was not read.

## Mechanism and comparison boundary

The accessible publisher excerpts describe ARMv8 software optimizations for both
2D and3D Winograd: transforms, data layouts, microkernels and parallelization.
This adds a modern implementation baseline alongside older3D hardware work.

It does not establish a measured energy benefit on a fixed-width systolic
interface or a calibration-free live quantization controller. Detailed integer
arithmetic, buffer schedules and causal-video contracts remain unreviewed.
Do not treat the restricted reading as evidence that those cases are absent.
