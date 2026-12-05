# S2D: Selective Spectral Decay for Quantization-Friendly Conditioning of Neural Activations

- Citation key: `chavan2026s2d`.
- Authors: Arnav Chavan; Nahush Lele; Udbhav Bamba; Sankalp Dayal; Aditi Raghunathan; Deepak Gupta.
- Publication: CVPR 2026, 12074–12083; arXiv:2602.14432.
- Primary sources: [paper](https://openaccess.thecvf.com/content/CVPR2026/papers/Chavan_S2D_Selective_Spectral_Decay_for_Quantization-Friendly_Conditioning_of_Neural_Activations_CVPR_2026_paper.pdf), [arXiv record](https://arxiv.org/abs/2602.14432).
- Reviewed: 2026-12-05. **Indexed primary abstract, introduction/related-work and overhead/conclusion excerpts**; complete PDF reading pending. Direct PDF access failed during this review.

## Contribution and relevance

S2D selectively regularizes dominant weight singular components during
fine-tuning to suppress activation outliers and improve later quantization.
The paper studies vision and vision-language models, including differences
between CLIP and increasingly trained SigLIP families. Its inspected discussion
amortizes periodic SVD work rather than treating that computation as free.

## Comparison boundary

Changing training or prepared weights to improve activation distributions is
an existing route, distinct from adapting current activation precision without
retraining. The reported association between weight spectra and outliers is
useful background for choosing models and diagnostics; it does not certify
individual runtime tensors or prescribe a cheap hardware controller. Full
implementation and cost details remain unread. Do not import training-time
quality improvements into an unchanged-model, current-statistics comparison.
No models or published measurements were reproduced here.
