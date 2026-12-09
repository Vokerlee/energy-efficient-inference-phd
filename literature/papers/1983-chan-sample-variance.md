# Algorithms for Computing the Sample Variance: Analysis and Recommendations

- Citation key: `chan1983variance`.
- Authors: Tony F. Chan; Gene H. Golub; Randall J. LeVeque.
- Version: The American Statistician37(3),242–247,1983; DOI10.1080/00031305.1983.10483115.
- Source: [primary text](https://doi.org/10.1080/00031305.1983.10483115).
- Reviewed: 2026-12-09. Focused primary reading of Section1, cancellation discussion and pairwise equation1.5 in the journal PDF; complete error-analysis proofs not audited. [Accessed PDF](https://math.pku.edu.cn/teachers/litj/notes/numer_anal/AmerStat_37_242_Chan_Variance.pdf).

## Mechanism and comparison boundary

Explains why subtracting a squared mean from a raw second moment can lose
accuracy when variance is small. Reviews updating, pairwise and shifted-data
algorithms and their rounding behavior. Pairwise combination of centered sums
is an established numerical tool, not a new inference contribution.

The paper explicitly considers unweighted samples. A weighted recurrence for
quantized-probability statistics needs its own derivation and finite arithmetic
enclosure; it is not automatically certified by citing the unweighted result.
Likewise, a nonnegative computed variance does not prove a conservative bound.

Use this source when selecting stable online statistics and distinguishing
raw-moment cancellation from actual neural-network error cancellation. Counter
widths, interval rounding, changing rescaling factors and hardware costs remain
separate implementation questions. No reported numerical experiment reproduced.
