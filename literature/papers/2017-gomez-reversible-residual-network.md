# The Reversible Residual Network: Backpropagation Without Storing Activations

- Citation key: `gomez2017revnet`.
- Aidan N. Gomez, Mengye Ren, Raquel Urtasun, Roger B. Grosse.
  Advances in Neural Information Processing Systems 30, 2017.
- [Proceedings and metadata](https://papers.neurips.cc/paper_files/paper/2017/hash/f9be311e65d81a9ad8150a60844bb94c-Abstract.html),
  [primary text](https://arxiv.org/html/1707.04585).
- Focused reading, 15 December 2026: Sections 3.1–3.2, including reconstruction,
  computational overhead and numerical-error qualification. Code and
  experiments not independently audited.

## Existing apparatus and transfer boundary

Additive coupling reconstructs block inputs instead of retaining activations.
The inspected discussion distinguishes exact-arithmetic inversion from float32
reconstruction error and charges recomputation. Non-reversible layers still
need saved activations.

Output-based recovery is therefore an existing architecture principle.
Applying it to an unchanged matrix operator requires an actual finite-format
decoder and retention schedule; abstract invertibility does not establish
bitwise recovery or an energy benefit. No kernel was reproduced.
