# Accurate Parallel Floating-Point Accumulation

- Citation key: `kadric2016accurate`.
- Authors: Edin Kadric; Paul Gurniak; André DeHon.
- Version: IEEE Transactions on Computers65(11), pp.3224–3238,2016; DOI10.1109/TC.2016.2532874.
- Source: [primary source](https://doi.org/10.1109/TC.2016.2532874).
- Reviewed: 2026-12-09. Publisher bibliographic record and indexed abstract/Section2.2 reference definition only. Author PDF direct access failed; complete algorithm/proof not reviewed.

## Mechanism and comparison boundary

Targets the correctly rounded exact real sum. The abstract describes
residue-preserving parallel reduction with iterative refinement and conservative
early termination. This target differs from reproducing a specified sequence of
intermediate rounded additions, as in Kapre/DeHon2007.

Use as a reference-semantics comparator; do not infer bit-identical sequential
replay from correct rounding of the exact sum. Full algorithm details, finite
edge cases, convergence proofs and FPGA implementation remain unreviewed here.
No source experiment was reproduced. The indexed excerpt establishes the target,
not the coverage or absence of other mechanisms throughout the full article.
