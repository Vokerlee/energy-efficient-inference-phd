# On the Space Complexity of Online Convolution

- Citation key: `andersson2025online`.
- Joel Daniel Andersson and Amir Yehudayoff. Preprint (2025).
- [Reviewed version](https://arxiv.org/abs/2505.00181v3).
- Reading scope: Abstract, streaming model on pp. 1–3 and statements of Theorems 3 and 4.

## What a real buffer measures

Each arriving scalar contributes to later outputs of a fixed lower
triangular Toeplitz operator. Continuity of the encoder from prefixes
to a real buffer constrains the number of real coordinates. The
decoder need not be continuous. The generating function of the
operator determines important distinctions between memory regimes.

Compare the information that has to survive a prefix. A dimension
bound with continuity of the encoder does not price discontinuous
records in bits, a choice of spatial order or selection of a rounding
scale by a subsequent operand. Conversely a packing bound on finite
values says little about continuous realizations.
