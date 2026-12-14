# RISC-V Integrated Matrix Extension: scale and accumulation semantics

- Citation key: `riscv2026imescales`.
- Author: RISC-V Integrated Matrix Extension contributors.
- Status: **draft snapshot 20261206, not ratified hardware**.
- Primary source: [pinned AsciiDoc](https://github.com/riscv/integrated-matrix-extension/blob/afef16dd2abb41fdc182effc93afb88b5083b15d/src/unpriv/integrated-matrix.adoc).
- Commit: `afef16dd2abb41fdc182effc93afb88b5083b15d`; source blob: `a5bcbeec6f3317f581cad249581c83d99704c7fc`.
- Focused primary reading, 2026-12-14: accumulation/rounding, E8M0 scale semantics and shortened groups; no implementation reproduced.

## Execution contract

Paired scales use an internal exponent sum, applied before the next required
rounding. Intermediate scale-product overflow in the accumulator format is
therefore avoided. Reduction groups stop at microscaling block boundaries;
implementation disclosures determine grouping and non-exact reduction behavior.

## Use and limits

A reference must preserve these rounding boundaries. A format label and output
width alone are insufficient. Compare exponent-based scaling with an explicitly
rounded scale-product model. This draft neither establishes our chip's behavior
nor imposes a common output-scale constraint on independently selected operands.
