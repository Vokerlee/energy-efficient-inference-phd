# ViM-Q: Scalable Algorithm-Hardware Co-Design for Vision Mamba Model Inference on FPGA

- Citation key: `lyu2026vimq`.
- Authors: Shengzhe Lyu; Yuhan She; Patrick S. Y. Hung; Ray C. C. Cheung; Weitao Xu.
- Version: arXiv 2605.01935v1, 3 May 2026; author record lists FCCM 2026 acceptance.
- Sources: [record](https://arxiv.org/abs/2605.01935v1), [primary text](https://arxiv.org/html/2605.01935v1).
- Reviewed: 2026-12-08. **Full-text focused reading:** Sections III-A/B, IV and V-A/B/C; unreproduced.

## Mechanism and comparison boundary

Prepared channel smoothing accompanies live token-wise activation maxima.
The FPGA quantizer reduces incoming tiles, forwards token scales through a FIFO
and converts activations to INT8. A tiled LUT/shift-add engine uses prepared
APoT weights; dequantization, bias and nonlinearities share postprocessing.
SSM state computation retains higher precision.

This establishes hardware live activation scaling and streamed quantizer/compute
integration outside Transformers. Generic hardware range selection is therefore
not new. Prepared smoothing and dynamic conversion are separate mechanisms.
Token buffering, reduction deadlines and rate matching need comparison with a
finite matrix interface. Author-reported FPGA/GPU results do not transfer to
another array, workload or energy model; evaluation figures were not audited.
