# Accurate Parallel Floating-Point Accumulation

- Citation key: `kadric2016accurate`.
- Authors: Edin Kadric; Paul Gurniak; André DeHon.
- Version: IEEE Transactions on Computers65(11), pp.3224–3238,2016; DOI10.1109/TC.2016.2532874.
- Source: [publisher](https://doi.org/10.1109/TC.2016.2532874);
  [author PDF](https://ic.ese.upenn.edu/pdf/parallel_fpaccum_tc2016.pdf).
- Reviewed 9 December 2026: publisher record and indexed abstract/Section 2.2
  definition only; direct PDF access failed then. Updated 13 December: author
  PDF accessed; introduction, Sections 2.1–2.2 and the related-work paragraph
  distinguishing Kapre/DeHon were inspected. Full algorithm, convergence proof,
  implementation and reported performance were not audited or reproduced.

## Mechanism and comparison boundary

Targets the correctly rounded exact real sum. The abstract describes
residue-preserving parallel reduction with iterative refinement and conservative
early termination. This target differs from reproducing a specified sequence of
intermediate rounded additions, as in Kapre/DeHon2007.

Use as a reference-semantics comparator; do not infer bit-identical sequential
replay from correct rounding of the exact sum. Full algorithm details, finite
edge cases, convergence proofs and FPGA implementation remain unreviewed here.
No source experiment was reproduced. Successful PDF access resolves the earlier
access limitation; the focused reading does not establish coverage or absence
of other mechanisms throughout the full article.
