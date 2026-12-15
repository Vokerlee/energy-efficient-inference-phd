# Expediting Neural Network Verification via Network Reduction

- Citation key: `zhong2023rednet`.
- Yuyi Zhong; Ruiwei Wang; Siau-Cheng Khoo.
- arXiv:2308.03330v2, 14 August 2023.
- [Primary text](https://arxiv.org/html/2308.03330v2).
- Focused reading, 15 December 2026: Section IV-A/Definition 1;
  Section IV-B/equations 4–8 and Lemma 1's proof. Later graph simplification,
  implementations and experiments were not audited or reproduced.

## Existing reduction principle

The method identifies ReLU neurons whose behavior is fixed over the declared
input region. Inactive neurons disappear; stable active portions are replaced
through composed affine connections. The inspected lemma preserves the
network's input-output function on that region.

Eliminating certified stable nonlinear behavior is therefore established.
It is a direct baseline for reducing a quantized-feedback problem after
certifying that some output codes cannot change. A claim of a new general
reduction principle would be unsupported. The inspected real-valued rewrites
do not establish native floating-point bit identity, cheap runtime mask
acquisition or target memory/energy savings. Those numerical and resource
obligations remain separate. No reported verification speed was transferred
to inference or to the current accelerator.
