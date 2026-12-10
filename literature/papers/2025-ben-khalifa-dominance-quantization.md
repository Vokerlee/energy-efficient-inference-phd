# Towards Bit-Level Dominance Preserving Quantization of Neural Classifiers

- Citation key: `benkhalifa2025dominance`.
- Authors: Dorra Ben Khalifa; Matthieu Martel.
- Publication: SOAP 2025, pages 22–27; DOI 10.1145/3735544.3735584.
- Sources: [author publication list](https://dbenkhalifa.github.io/publications/); [ACM presentation abstract](https://www.youtube.com/watch?v=oSguiyARb2g); [primary manuscript, access denied](https://hal.science/hal-05750722v1/file/3735544.3735584.pdf).
- Reading: primary presentation abstract and author metadata checked 2026-12-10. Manuscript retrieval was blocked; derivations remain unread. No results reproduced.

## Reported contribution

The abstract describes static precision selection intended to preserve the classifier's dominant class across inputs. It combines dot-product error bounds and an optimization problem rather than using only a generic output-norm objective.

## Comparison boundary

It is relevant prior work for connecting numerical precision to a decision-level guarantee. A classification-preserving objective and static analytical allocation are not new by themselves. Actual input-domain assumptions, treatment of small margins, numerical formats and proof conditions require the manuscript. Do not interpret the abstract as a verified universal guarantee or a demonstrated pre-GEMM activation controller. Generative quality and runtime observation cost are different questions.
