# Accuracy and Stability of Numerical Algorithms, second edition

- Citation key: `higham2002accuracy`.
- Author: Nicholas J. Higham.
- Publication: SIAM,2002; second edition.
- Sources: [publisher excerpts](https://doi.org/10.1137/1.9780898718027); [author's ASNA02 lecture](https://www.maths.manchester.ac.uk/~higham/talks/asna02.pdf).
- Reviewed: 2026-12-09; publisher excerpts from Chapters1–3 and lecture pages3/6–8. **Not a full-book reading.**

## Numerical foundation and comparison boundary

The excerpts introduce floating-point models and rounding analysis of ordered
inner products. The lecture states the standard relative-rounding model,
Sterbenz's exact-subtraction condition and the distinction between fused
multiply-add and separately rounded operations.

These foundations support explicit arithmetic contracts for quantization
residuals and accumulation. An exact residual subtraction does not make its
preceding rescaling or addition exact. Likewise a real-arithmetic invariant
needs additional terms before it becomes a finite-arithmetic certificate.

Standard relative-error analysis has range assumptions; underflow, overflow,
flush-to-zero behavior and nonstandard accelerator arithmetic need their own
contracts. The lecture's exact-subtraction statement explicitly excludes
underflow. A library comparison or a few witnesses does not prove that a
physical device follows the assumed arithmetic.

Classical rounding analysis is supporting mathematics, not by itself a new
adaptive inference or simulation contribution.
