# Revisiting Redundancy in Diffusion Transformers: A Temporal-Spatial Joint Caching Strategy for Efficient Sampling

- Citation key: `du2026temporalspatialcache`.
- Authors: Chenxi Du; Yongheng Deng; Ju Ren; Yaoxue Zhang.
- Publication: ACM, 2026; DOI `10.1145/3770854.3780174`.
- Sources: [publisher record](https://doi.org/10.1145/3770854.3780174), [official ACM presentation metadata](https://www.youtube.com/watch?v=tiEbpaC0MsQ), [indexed abstract](https://www.scilit.com/publications/11e2e05023f77fdeeaf9ff77bac7a198).
- Screened: 2026-12-07. **Abstract screening only**. Publisher full text was inaccessible; no implementation or results reproduced.

## Mechanism and comparison boundary

The indexed abstract describes training-free selection among full computation,
temporal caching and reuse across adjacent transformer blocks. It uses
second-order divided differences, interpolation and bounded cache distance.
Its stated spatial reuse concerns adjacent blocks, not necessarily adjacent
token rows under one fixed matrix.

This is relevant prior against claiming novelty for runtime choice between
compute and reuse, or for observing that redundancy varies during sampling.
It does not, at this reading level, establish exact integer bit-plane replay,
register costs, an accelerator implementation or our proposed hardware mapping.
Do not infer their absence without the full text. Retrieve the primary paper
before making a detailed novelty or efficiency comparison.
