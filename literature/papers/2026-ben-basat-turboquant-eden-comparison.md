# A Note on TurboQuant and the Earlier DRIVE/EDEN Line of Work

- Citation key: `benbasat2026turboquanteden`.
- Authors: Ran Ben-Basat; Yaniv Ben-Itzhak; Gal Mendelson; Michael Mitzenmacher; Amit Portnoy; Shay Vargaftik.
- Version: arXiv2604.18555v1, 20 April2026; preprint comparison note.
- Source: [primary text](https://arxiv.org/html/2604.18555v1).
- Reviewed: 2026-12-09; Sections2–4/6, with Section5's stated empirical scope. No reproduction.

## Mechanism and comparison boundary

Relates TurboQuant's reconstruction to earlier rotated scalar quantizers.
Distinguishes the MSE-minimizing scale from the scale used for unbiasedness,
and identifies stronger EDEN/DRIVE controls for residual QJL comparisons.
Both scale selection and one-bit residual reconstruction already have a
substantial analytical history.

The authors report accuracy advantages for EDEN in their comparisons; these
are attributed claims, not independently reproduced results here or universal
dominance for every task and hardware budget. Runtime is not compared.

Section6 warns that replacing uniform rotations by a single Hadamard transform
can break unbiasedness on adversarial inputs. A practical fast transform and
the random law assumed by a theorem must be distinguished. The note motivates
stronger controls; it does not close all format-compatible or hardware-constrained
quantization questions.
