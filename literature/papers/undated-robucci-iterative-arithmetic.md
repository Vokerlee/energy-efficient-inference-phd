# Lecture 18: Iterative Arithmetic Implementations

- Citation key: `robucciiterativearithmetic`.
- Author: Ryan Robucci, UMBC.
- Type: undated primary teaching material, not a research paper.
- Source: [author lecture](https://eclipse.umbc.edu/robucci/cmpeRSD/Lectures/Lecture18__Iterative_Implementations_of_Elementary_Arithmetic_Functions/).
- Reviewed: 2026-12-11. Focused reading: Simple Iterative Long Division and Iterative Division of Integers (Restoring/UNDO); other arithmetic and circuit depictions unaudited.

The integer algorithm selects quotient bits from most significant to least,
using shifted-divisor comparisons and conditional subtraction. Its displayed
restoring pseudocode accepts equality; some introductory prose uses strict
comparisons, so boundary behavior must be specified explicitly. The lecture
also cautions that presented algorithms do not settle final hardware details.

This is established arithmetic support for a strong full-table comparator:
an observed sum/cap ratio can select one prepared support entry instead of
scanning every affine line. Storage, lookup service, datapath width, latency
and throughput remain separate implementation costs. This application is our
deduction, not a quantization algorithm or performance result from the lecture.
The cited Koren textbook was not independently inspected.
