# Fast Interval Matrix Multiplication

- Citation key: `rump2012fastinterval`.
- Siegfried M. Rump; Numerical Algorithms61(1),1–34,2012.
- DOI: [10.1007/s11075-011-9524-z](https://doi.org/10.1007/s11075-011-9524-z).
- [Author's publication preprint](https://www.tuhh.de/ti3/paper/rump/Ru11a.pdf).
- Reviewed13December2026: introduction, Section2/Theorem2.1, Section4.1
  and Section4.2/Algorithm4.3 plus surrounding bound discussion. Conversion
  optimality proofs, later interval-interval algorithms and experiments were
  not audited or reproduced.

## Strong practical comparator

The paper trades enclosure width against matrix-product work. Section4.1
explicitly mentions replacing an absolute-product error calculation with row/
column maximum estimates, while warning about magnitude dependence. Cheap
norm/max summaries are therefore already part of verified matrix arithmetic.

Algorithm4.3 uses two point matrix products for a point-times-interval
inclusion. Its error theorem has an execution-order premise and includes
underflow. These operations and their rounding requirements remain paid.

A native-reference, quantized-code certificate has a different observation
contract from an enclosure of the real interval product. That difference does
not establish novelty of grouped summaries or directed intervals. Any proposed
simulation benefit needs comparison with these existing constructions, sound
native rounding and equally informed implementations. No claimed published
speed result was reproduced here.
