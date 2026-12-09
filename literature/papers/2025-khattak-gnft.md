# Generalized Methodology for Determining Numerical Features of Hardware Floating-Point Matrix Multipliers: Part I

- Citation key: `khattak2025gnft`.
- Authors: Faizan A. Khattak; Mantas Mikaitis.
- Publication: IEEE HPEC 2025; DOI 10.1109/HPEC67600.2025.11196657.
- Sources: [institutional record](https://eprints.whiterose.ac.uk/id/eprint/231310/); [accepted manuscript](https://eprints.whiterose.ac.uk/id/eprint/231310/1/khmi25.pdf).
- Reading: primary-indexed PDF excerpts from §§II–III and results, 2026-12-09.
  Direct full-PDF opening failed; complete algorithms and artifact not audited.

## Mechanism and boundary

Derives test expressions parameterized by input/output precision rather than
hard-coded device constants or exhaustive search. Tests have dependencies:
normalization and alignment assumptions affect interpretation. Generic
format-aware constructive probes are therefore already established.

Consumer GPU tests provide a hardware comparison, not universal structural
identification. Reported detectable carry counts must be separated from an
assumed physical accumulator width and from the later
[refined software models](2025-khattak-tensor-core-models.md).
