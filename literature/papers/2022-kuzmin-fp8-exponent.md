# FP8 Quantization: The Power of the Exponent

- Citation key: `kuzmin2022fp8exponent`.
- Authors: Andrey Kuzmin; Mart Van Baalen; Yuwei Ren; Markus Nagel; Jorn Peters; Tijmen Blankevoort.
- Publication: NeurIPS 2022.
- [Conference primary PDF](https://papers.nips.cc/paper_files/paper/2022/file/5e07476b6bd2497e1fbd11b8f0b2de3c-Paper-Conference.pdf).
- Focused reading, 14 December 2026: Abstract, Sections 2–3.1 and equation 4. Scalar-product analysis, Appendix integration details, learned-scale implementation and network experiments were not audited or reproduced.

## Existing analysis and the empirical-observer question

The paper analyzes floating quantization grids, bias/scale and exponent allocation using distributional expected squared error. Rounding and clipping terms are explicit. Subnormal values and nonstandard bias/scale choices are part of the model.

Thus FP8 format selection by error analysis, binade structure and scale flexibility are established foundations. A fixed-source empirical squared-error summary under append operations has a different information and acquisition contract. That distinction alone is not novelty; a new summary must justify its exact merge/query behavior and cost against direct quantization and existing statistical analysis. Source MSE is not automatically a certified receiving-output or task-quality bound.
