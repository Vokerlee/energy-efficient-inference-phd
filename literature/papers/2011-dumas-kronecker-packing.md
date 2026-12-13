# Simultaneous Modular Reduction and Kronecker Substitution for Small Finite Fields

- Citation key: `dumas2011kronecker`.
- Jean-Guillaume Dumas; Laurent Fousse; Bruno Salvy.
- Journal of Symbolic Computation 46(7), 823–840, 2011;
  [publisher metadata](https://www.sciencedirect.com/science/article/pii/S0747717110001458),
  DOI [10.1016/j.jsc.2010.08.015](https://doi.org/10.1016/j.jsc.2010.08.015).
- Reviewed 13 December 2026: [primary arXiv manuscript](https://arxiv.org/pdf/0809.0063v1),
  Section 2.1, Section 2.3/Theorem 2 statement, Section 7.1 and opening 7.2.
  Full modular proofs, implementations and experiments were not reproduced.
  The arXiv record dates v1 to 2008; the rendered PDF's date is not the journal
  publication date. Complete equivalence of manuscript and journal text is unchecked.

## Existing numerical packing and cost separation

Kronecker evaluation packs coefficients into machine numbers under explicit
size bounds, including floating-point realizations. Compressed matrix arithmetic
separates compression, multiplication and extraction, noting their costs and
reuse. Thus packing source information into numeric outputs is established.

A BF16/FP32 application must separately prove representable coefficients,
intermediate exactness, exponent headroom and decoding costs. This source does
not establish a native neural observer, target-chip performance or an efficient
encoding for arbitrary activation tensors.
