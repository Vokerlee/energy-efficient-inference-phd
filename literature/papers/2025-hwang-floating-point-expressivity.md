# Floating-Point Neural Networks Can Represent Almost All Floating-Point Functions

- Citation key: `hwang2025floatingexpressivity`.
- Authors: Geonho Hwang; Yeachan Park; Wonyeol Lee; Sejun Park.
- Publication: ICML2025, PMLR267,26412–26432.
- Sources: [proceedings](https://proceedings.mlr.press/v267/hwang25b.html); [author manuscript](https://wonyeol.github.io/papers/2025-icml.pdf).
- Reviewed14December2026: focused Definition3.1, Condition1, Theorem3.4 statement, Definitions4.3/4.5, Lemmas4.6–4.9 and Section4.3 proof, AppendixC.4 local proof. Complete universality proof and other appendices not independently audited; no implementation reproduced.

## Established mechanism and transfer boundary

The paper relates finite-input distinguishability to representability. Its
sequential-addition construction uses native rounding to separate input
intervals; AppendixC.4 explicitly enlarges a positive difference by additions.
Thus rounded additions as distinguishers, and amplification without an explicit
large multiplication, are direct prior.

The paper's finite arithmetic, activation-generated constants and function
representation task must remain explicit. Its results do not directly price a
restricted continuation grammar, retained source bits, a specified FP8 error
query or accelerator service. Those narrower claims need their own derivation;
they do not establish priority merely by changing the output query.

The [2026 extension](2026-park-floating-point-execution-expressivity.md)
also considers reduction order and inexact activation implementations.
