# LTX-Video: Realtime Video Latent Diffusion

- Citation key: `hacohen2024ltxvideo`.
- Authors: Yoav HaCohen; Nisan Chiprut; Benny Brazowski; Daniel Shalem; Dudu Moshe; Eitan Richardson; Eran Levin; Guy Shiran; Nir Zabari; Ori Gordon; Poriya Panet; Sapir Weissbuch; Victor Kulikov; Yaki Bitterman; Zeev Melumian; Ofir Bibi.
- Publication: arXiv2501.00103v1, submitted2024-12-30.
- Source: [author text](https://arxiv.org/html/2501.00103v1).
- Reviewed: 2026-11-30. Status: **full-text focused reading**, Section2.1, Figure4, Section2.1.6.

## Findings and relevance

Video compression combines3D convolutions, spatial/temporal downsampling and
a timestep-conditioned denoising decoder. The first frame has a distinct
causal treatment. Separable spatial/temporal and full3D convolutions were
compared during model development. Video decoding is therefore a relevant
convolution workload alongside transformer denoising.

## Limits

Compression ratios and H100 generation time are not decoder energy shares.
The paper does not establish quantized Winograd quality or a bank schedule.
Later LTX checkpoint variants must be profiled from their pinned configuration;
noise injection and timestep conditioning must be preserved in numerical tests.
