# FPChecker documentation: Rounding Error Tracking

- Citation key: `llnl2026fpcheckerrounding`.
- Source owner: Lawrence Livermore National Laboratory; project documentation, not a separately reviewed paper.
- Source: [primary documentation](https://fpchecker.org/rounding-error-tracking.html).
- Reviewed: 2026-12-12, “What Is Being Tracked”, accumulation workflow and limitations. No build or implementation reproduction.

## Mechanism and comparison boundary

Documents compile-time instrumentation that recomputes FP32 operations in
FP64, records error metadata and propagates it to later operations and source
reports. The documented mode is limited to FP32 programs. Higher-precision
recomputation is an explicit cost, not intrinsic hardware information.

Operation-level error tracking and using its reports for precision tuning
are established practices. An online matrix primitive would need a cheaper
observation path and a declared reference; FP64 recomputation is not generally
an exact-real oracle. Documentation alone establishes neither sound hardware
enclosures nor end-to-end network accuracy or energy savings.
