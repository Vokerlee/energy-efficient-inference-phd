# Sigma Delta Quantization for Images

- Citation key: `lyu2020images`.
- He Lyu and Rongrong Wang. [2020 preprint](https://arxiv.org/abs/2005.08487).
- Reviewed 21 December 2026. Focused reading of the [primary text](https://arxiv.org/pdf/2005.08487), especially Section 2.2, the state equation, update and alphabet bounds.

## Construction

The first-order two-dimensional scheme combines residuals from the left
and above and subtracts the upper-left residual before quantizing a pixel.
The difference between input and output is a mixed finite difference of
the state. This is a ready-made construction for controlling sums along
either axis. A finite output alphabet must accommodate the feedback.

## Limit for accelerator design

The recurrence supplies an upper bound on the state needed in a particular
scan. An architectural necessity claim must cover other encoders and other
orders. Image reconstruction error and the errors of several reductions
reading the same activation are distinct specifications.
