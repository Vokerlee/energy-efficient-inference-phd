# Unified LMI-based design of Delta-Sigma modulators

- Citation key: `tariq2016weightednoise`.
- Authors: M. Rizwan Tariq; Shuichi Ohno.
- Publication: EURASIP Journal on Advances in Signal Processing2016, article29.
- Sources: [primary HTML](https://doi.org/10.1186/s13634-016-0326-2); [2017 erratum](https://doi.org/10.1186/s13634-017-0454-3).
- Reviewed: 2026-12-09; Sections2–3 and erratum. Full proof audit and reproduction not performed.

## Mechanism and comparison boundary

Designs FIR error-feedback filters for a specified downstream weighting system.
H2, H-infinity and impulse-response l1 criteria express different error
objectives. Linear matrix inequalities and semidefinite optimization provide
prepared filter designs. Receiver-weighted noise shaping and deterministic
norm bounds are established principles.

The variance interpretation assumes independent quantization errors;
deterministic induced-norm bounds have different premises. Nonsaturation and
the declared stability conditions must remain explicit. This is a fixed LTI
system design, not a demonstrated per-tile neural activation controller.

The erratum reports missing minus signs throughout the published PDF. Use
the HTML alongside the correction before reusing equations; extracted PDF
formulas are not reliable evidence of their intended signs.

Applying these ideas online requires pricing statistics, state, coefficient
updates and memory service. The reviewed results do not establish precision
selection or energy savings on a neural matrix accelerator.
