# CATS: Contextually-Aware Thresholding for Sparsity in Large Language Models

- Citation key: `lee2024cats`.
- Authors: Donghyun Lee; Je-Yong Lee; Genghan Zhang; Mo Tiwari; Azalia Mirhoseini.
- Publication: COLM 2024.
- Sources: [author-hosted conference PDF](https://zhang677.github.io/publications/cats2024.pdf); [conference record](https://openreview.net/forum?id=v3w2a7EInO).
- Reviewed: 2026-12-11. Focused PDF-text reading: Sections 3–4.3. OpenReview access returned a browser challenge; artifacts and results not reproduced.

## Mechanism and comparison boundary

Calibrates a cutoff from gate activations on 500 samples. Thresholded SiLU
gates select corresponding up-projection columns and down-projection rows.
Algorithm 1 evaluates the gate first and uses its mask for the remaining
products; its custom kernel targets weight traffic in small-batch inference.

Thus using an ordinary branch output to control another branch is established
prior. A live gate does not imply live threshold fitting or a numerical-error
guarantee. Compare native tile selection, shared-input rereads and retained
state separately. GPU latency does not price a systolic implementation.
