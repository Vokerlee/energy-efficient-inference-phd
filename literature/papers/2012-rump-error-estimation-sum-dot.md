# Error Estimation of Floating-Point Summation and Dot Product

- Citation key: `rump2012errorestimation`.
- Siegfried M. Rump; BIT Numerical Mathematics52(1),201–220,2012.
- DOI: [10.1007/s10543-011-0342-4](https://doi.org/10.1007/s10543-011-0342-4).
- [Author's accepted preprint](https://www.tuhh.de/ti3/paper/rump/Ru11.pdf),
  headed18May2011; [institute publication list](https://www.tuhh.de/ti3/publications_all_authors.shtml?lang=de).
- Reviewed13December2026: Section2, Equations2.2–2.4 and2.9–2.11;
  Section4 opening and Theorem4.3/proof. Later algorithms, experiments and
  present implementations were not audited or reproduced.

## Native range foundation

Gradual underflow requires an absolute product-error allowance; floating-point
addition/subtraction needs no such term. The dot-product theorem includes
underflow explicitly. Sharper summation bounds have evaluation-order premises;
they cannot be copied to another reduction graph without checking them.

This supports a conservative source-only bound for related, unequal GEMM
inputs. It does not supply our particular grouped weight summaries, cheap
admission check or adaptive-policy comparison. A second absolute-product GEMM
is still expensive, and verifying a reference's range after computing it does
not establish an inexpensive online guard. These are construction obligations,
not evidence of a new roundoff theorem. Custom arithmetic and FTZ need their
own contracts.
