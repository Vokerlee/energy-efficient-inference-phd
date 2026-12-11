# QDOT: Quantized Dot Product Kernel for Approximate High-Performance Computing

- Citation key: `diffenderfer2021qdot`.
- Authors: James Diffenderfer; Daniel Osei-Kuffuor; Harshitha Menon.
- Version read: arXiv2105.00115v1, 2021; [primary PDF](https://arxiv.org/pdf/2105.00115).
- Related journal publication: [A Framework for Error-Bounded Approximate Computing, with an Application to Dot Products](https://doi.org/10.1137/21M1406994), 2022. The journal full text was not read.
- Reading: focused Sections 2, 3.1–3.2 and 4.1 of the preprint PDF, 2026-12-11; unreproduced.

## Mechanism and comparison

Current operand exponents determine bins and their precision or perforation before dot-product execution. This is direct prior for runtime, tolerance-driven precision selection. Integer exponent preprocessing and parameter-selection cost are explicit.

Preprint Theorem 3.3 requires the largest product exponent not to exceed the result exponent. The cancellation-sensitive alternative needs the latter. Theorem 3.5 gives a nonempty-bin multiplier; Section 4.1 divides the requested tolerance by that count. These conditions must accompany any reused relative guarantee.

The reported computation-only speed excludes selection; selection dominates the evaluated end-to-end implementation. This motivates efficient observers, not a proof that all later QDOT variants fail. Mapping pair-specific selection to one shared activation representation for an entire matrix tile changes observation work, formats and attainable error. Its analysis also cannot substitute for the target device's accumulation semantics. No neural-quality or target-energy result follows here.
