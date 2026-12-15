# Optimal Quantization Using Scaled Codebook

- Citation key: `idelbayev2021scaledcodebook`.
- Authors: Yerlan Idelbayev; Pavlo Molchanov; Maying Shen; Hongxu Yin; Miguel Á. Carreira-Perpiñán; Jose M. Alvarez.
- Publication: CVPR 2021; DOI [10.1109/CVPR46437.2021.01192](https://doi.org/10.1109/CVPR46437.2021.01192).
- [Author-hosted paper](https://faculty.ucmerced.edu/mcarreira-perpinan/papers/cvpr21.pdf); [NVIDIA publication record](https://research.nvidia.com/publication/2021-06_optimal-quantization-using-scaled-codebook).
- Focused reading, 15 December 2026: introduction/problem (1), Sections 3.1–3.3 including Lemma 3.1's region argument, and Section 4/4.1 algorithm and complexity discussion. Pseudocode was not implemented or independently validated; experiments were not reproduced.

## Existing result and relevant baseline

For a fixed codebook and sorted scalar data, the paper characterizes the
jointly optimal scale and assignments through scale regions with constant
nearest assignments. It reports an exact search costing O(NK log K), where
N counts source values and K codebook entries. The stated analysis excludes
sorting. Fixed-assignment least-squares scale fitting and globally optimal
scaled-codebook search are therefore established baselines.

## Transfer limits

Optimizing one observed block differs from expected-risk analysis over block
ensembles, or a worst-case admission certificate. The mathematical search
does not establish affordable streaming hardware, one-pass live activation
selection, a rounded decoder contract or receiving-matrix output quality.
Those properties require separate analysis and a matched implementation.
An existing technical-disclosure review covers related scale optimization;
this paper provides the earlier peer-reviewed comparator without inheriting
an implementation validation from that disclosure.
