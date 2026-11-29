# High-Resolution Image Synthesis with Latent Diffusion Models

- Citation key: `rombach2022latentdiffusion`.
- Authors: Robin Rombach; Andreas Blattmann; Dominik Lorenz; Patrick Esser; Björn Ommer.
- Publication: CVPR, 2022; reviewed arXiv:2112.10752v2, 2022-04-13.
- Source: [paper](https://arxiv.org/abs/2112.10752v2); [reviewed full text](https://arxiv.org/html/2112.10752v2).
- Reviewed: 2026-11-30. Status: **full-text focused reading**.
- Reading focus: §§3.1–3.3, compression tradeoffs in §4.1, and evaluation scope in Appendices E.3.5 and F.

## Contribution and relevance

A perceptual autoencoder maps images into a smaller spatial latent. A
time-conditioned UNet performs repeated denoising there, followed by one
decoder pass to produce the image. Cross-attention supplies conditioning.
The compression factor trades reconstruction quality against the complexity
of the generative stage; compression and quantization are distinct mechanisms.

This supplies an architectural reason to separate denoiser, conditioning and
decoder measurements. A convolution-heavy decoder alone does not establish
where a complete diffusion pipeline spends energy. The denoising step count,
latent resolution and guidance configuration affect that denominator.

## Comparison boundary

Reported quality/compute comparisons concern trained model and sampler
configurations. Appendix E.3.5 uses fewer samples for some efficiency plots
than for main quality tables. It is not a target-array energy study or an
activation-precision controller.

Decoder pixel agreement is useful for numerical diagnosis but does not replace
generation-quality evaluation. This 2022 UNet architecture also cannot supply
operator proportions for later diffusion transformers or video autoencoders;
those require their own pinned implementations and shapes.
