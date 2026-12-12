# Instruction and Logic for Detecting Numeric Accumulation Error

- Citation key: `pardo2018numericerror`.
- Authors/inventors: Ilan Pardo; Oren Ben-Kiki.
- Publication: US20180088941A1, published 29 March 2018.
- Source: [primary technical text](https://patents.google.com/patent/US20180088941A1/en).
- Reviewed: 2026-12-12, full-text focused reading: Description accompanying Figures 18–20 and NAEP/NAENZ controls; unreproduced.

## Mechanism and comparison boundary

Discloses execution-unit inspection of mantissa information lost during
floating-point operations. Programmable thresholds may count discarded bits,
nonzero discarded bits, or a percentage of the mantissa; controls and flags or
interrupts expose selected events to software.

This is precedent for ISA-configured intrinsic numerical-loss notification.
A count of lost mantissa bits is not, by itself, the signed accumulated error,
a final relative-error bound, or a neural-output guarantee. The technical text
was inspected; its circuits, thresholds and workloads were not reproduced.
No patent validity, status, scope or freedom-to-operate conclusion is made.
