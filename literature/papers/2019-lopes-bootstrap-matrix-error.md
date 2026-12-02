# A Bootstrap Method for Error Estimation in Randomized Matrix Multiplication

- Citation key: `lopes2019bootstrapmatmul`.
- Authors: Miles E.Lopes; Shusen Wang; Michael W.Mahoney.
- Publication: Journal of Machine Learning Research20(39),2019,1–40.
- Source: [primary journal record](https://jmlr.org/beta/papers/v20/17-451.html); [manuscript](https://jmlr.org/papers/volume20/17-451/17-451.pdf).
- Reviewed:2026-12-02. Abstract and targeted manuscript passages on error quantiles, input-specific tradeoffs and bootstrap/extrapolation cost; full theorem assumptions were not exhaustively reviewed.

## Mechanism and comparison boundary

Estimates accuracy versus sketch dimension for randomized multiplication
through bootstrap and extrapolation. This is prior statistical estimation of
input-dependent approximation error beyond generic worst-case norm bounds.

The random error here comes from the multiplication approximation itself.
An observer projecting deterministic quantization error introduces a different
randomness source. Neither confidence statements nor bootstrap costs transfer
automatically. Fixed sketch reuse under adaptive controller decisions also
requires its own analysis.

Useful as a methodological comparator when separating an empirical error
estimate from a valid confidence guarantee. It does not by itself establish
a hardware-cheap observer, neural task-quality bound or a quantization/lowering
policy. No bootstrap controller or result was reproduced in our experiments.
