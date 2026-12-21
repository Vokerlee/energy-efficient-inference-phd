# FQ-ViT: Post-Training Quantization for Fully Quantized Vision Transformer

- Citation key: `lin2022fqvit`.
- Authors: Yang Lin, Tianyu Zhang, Peiqin Sun, Zheng Li and Shuchang Zhou.
- Publication: IJCAI, pp. 1173–1179, 2022. DOI 10.24963/ijcai.2022/164.
- Source: [proceedings and paper](https://ijcai.org/proceedings/2022/164).
- Reviewed: 2026-12-21. **Focused primary-text reading**, Section 3.2 and Equations 7–14.

Power-of-Two Factor uses per-channel dyadic factors together with a
layer-level scale and zero point. Its LayerNorm control shifts the
integer values to a common scale before computing mean and variance.
That establishes dyadic alignment before nonlinear normalization in
post-training quantization. Compare the prepared factors and
per-element alignment to live block exponents, partial moment
accumulation and the service of any fallback. Accuracy on the
paper's classification and detection tasks does not certify these
runtime choices.
