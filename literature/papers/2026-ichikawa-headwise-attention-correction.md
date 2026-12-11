# Efficient Vision Transformers via Token Merging with Head-Wise Attention Correction

- Citation key: `ichikawa2026hac`.
- Authors: Yuki Ichikawa; Masato Motomura; Thiem Van Chu; Daichi Fujiki.
- Publication: WACV 2026, 3908–3917.
- Sources: [primary paper](https://openaccess.thecvf.com/content/WACV2026/papers/Ichikawa_Efficient_Vision_Transformers_via_Token_Merging_with_Head-wise_Attention_Correction_WACV_2026_paper.pdf); [supplement](https://openaccess.thecvf.com/content/WACV2026/supplemental/Ichikawa_Efficient_Vision_Transformers_WACV_2026_supplemental.pdf).
- Reviewed: 2026-12-11. Focused primary reading: Sections 3–4 and supplement A, C.2, D.2; experiments not reproduced.

## Mechanism and comparison boundary

Connects token-merging attention distortion to query/key weights and a
bilinear covariance identity. Statistical HAC adds calibrated head-specific
diagonal score corrections. Learned HAC maps token sizes to corrections and
changes off-diagonal scores as well. The supplement reports diagonal-access
overhead and mixed results across models.

Covariance-based diagonal correction is therefore established prior. Runtime
quantization residuals have different provenance, but that alone does not
establish a new correction principle. This paper's calibrated or learned
corrections do not establish pointwise error nonincrease or an autonomous
activation-precision controller. Its GPU overhead motivates inspecting
correction placement; it is not a target-chip energy measurement.
