# Numerical behavior of NVIDIA tensor cores

- Citation key: `fasi2021tensorcorenumerics`.
- Authors: Massimiliano Fasi; Nicholas J. Higham; Mantas Mikaitis; Srikara Pranesh.
- Publication: PeerJ Computer Science 7:e330 (2021); DOI 10.7717/peerj-cs.330.
- Source: [primary published text](https://pmc.ncbi.nlm.nih.gov/articles/PMC7959640/).
- Reading: accumulator feature, normalization and carry-test discussion,
  2026-12-09; software not reproduced.

## Mechanism and boundary

Uses deliberately constructed inputs to investigate multiplication, alignment,
subnormals, normalization and accumulation on V100, T4 and A100. Numerical
testing of matrix units is an established method.

The rounding interpretation needs the later distinction between alignment
truncation and correctly rounded toward-zero addition in
[Valpey et al.](2025-valpey-smt-tensor-cores.md). Preserve the historical result
without treating it as the final specification of every GPU generation.
Neither selected test agreement nor a carry witness uniquely identifies an
arbitrary internal implementation.
