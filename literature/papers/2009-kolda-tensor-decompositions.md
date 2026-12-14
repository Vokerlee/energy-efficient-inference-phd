# Tensor Decompositions and Applications

- Citation key: `kolda2009tensor`.
- Tamara G. Kolda; Brett W. Bader. SIAM Review 51(3), 455–500, 2009.
- DOI: `10.1137/07070111X`; [author-hosted paper](https://www.kolda.net/publication/TensorReview.pdf).
- Reviewed 14 December 2026: Section 4 opening, Tucker2 description and
  Section 4.1 rank definitions. Other decompositions, algorithms and
  applications were not independently audited or reproduced.

## Established abstraction and transfer boundary

Mode ranks describe dimensions of tensor unfoldings and differ from the
minimum number of rank-one terms. Exact Tucker factorization retains these
active spaces; Tucker2 leaves one mode uncompressed.

This already supplies the algebraic basis for representing a bilinear map
through limited source and output spaces. Renaming those bounds as native
instruction capacities is not a new general apparatus. Adapter construction,
finite arithmetic, storage and physical service require additional analysis;
an exact real factorization does not establish a cheap executable mapping.
