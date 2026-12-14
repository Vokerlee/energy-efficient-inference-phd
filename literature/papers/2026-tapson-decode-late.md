# Decode Late, Multiply Once: Rethinking the Dot Product for Quantized Weights

- Citation key: `tapson2026decodelate`.
- Jonathan Tapson; arXiv:2610.31913v1, 22 October 2026; preprint.
- [Primary text](https://arxiv.org/html/2610.31913v1).
- Reviewed 14 December 2026: Sections 2–4, Section 9 caveats and Section 10 numerical-behavior opening. Full hardware/proof audit and reproduction not performed.

## Existing alternative arithmetic organization

Weight codes address bins of activation sums; decoded coefficients multiply
the bins after accumulation. Group-wise scales apply the method separately
per group. Bin storage, addressing and additions remain paid, so multiplier
count reduction is not the total energy gain.

The integer refactoring is exact. Floating addition order changes; reported
random trials are not a universal error guarantee. The hardware caveats also
distinguish synthesized components from projected sharing. This is a strong
comparison for code-aware computation, not proof of speed, power or accuracy
on the target array.
