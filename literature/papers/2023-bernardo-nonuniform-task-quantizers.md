# Design and Analysis of Hardware-Limited Non-Uniform Task-Based Quantizers

- Citation key: `bernardo2023nonuniformtask`.
- Neil Irwin Bernardo; Jingge Zhu; Yonina C. Eldar; Jamie Evans.
- IEEE Transactions on Signal Processing 71, 1551–1562, 2023; DOI 10.1109/TSP.2023.3269911.
- Primary: [arXiv v2](https://arxiv.org/html/2208.07525v2) and [author-hosted published PDF](https://www.weizmann.ac.il/math/yonina/sites/math.yonina/files/Design_and_Analysis_of_Hardware-Limited_Non-Uniform_Task-Based_Quantizers.pdf).
- Reviewed 2026-12-15: Section II, Restriction 1, Propositions 1–2 and Appendix A–B arguments in the preprint; corresponding published assumptions/statements/proof text checked. Theorem 1 statement only; optimization proof and experiments not audited.

## Mechanism and caution for reuse

Studies nonuniform task quantization through generalized Bussgang analysis. The inspected restriction decorrelates quantizer inputs; centroid reconstruction is also assumed. Before reusing diagonal-gain or residual-covariance conclusions for non-Gaussian activations, verify the required nonlinear cross moments. This review does not certify that covariance decorrelation alone supplies them. The general apparatus is prior; native costs and a live guarantee require separate evidence.
