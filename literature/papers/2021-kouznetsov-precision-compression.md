# A note on precision-preserving compression of scientific data

- Citation key: `kouznetsov2021precisioncompression`.
- Author: Rostislav Kouznetsov.
- Geoscientific Model Development 14, 377–389, 2021.
- DOI: [10.5194/gmd-14-377-2021](https://doi.org/10.5194/gmd-14-377-2021).
- [Publisher's full text](https://gmd.copernicus.org/articles/14/377/2021/).
- Focused reading, 15 December 2026: abstract, Sections 2–3 and their precision-trimming/error discussion. Appendix implementations, later experiments and datasets were not independently validated or reproduced.

## Relevant established baseline

Compares bit shaving, setting, grooming, midpoint replacement and mantissa
rounding. Integer bit operations implement the trimming; rounding convention
affects bias and repeated trimming. The paper also distinguishes per-value
errors from artifacts in multipoint statistics.

Tolerance-guided reduction of floating mantissas and retaining an ordinary
numerical array are therefore established compression mechanisms. A new
operand encoding needs a stronger claim than reducing tail bits.

## Transfer boundary

A reconstruction-error bound is distinct from preserving future decisions or
commuting with a particular query program. The inspected material does not
validate an FP8 frame, scalar monitoring throughput or accelerator energy.
Absolute/relative precision, mantissa/exponent boundaries and the actual
rounding rule must remain explicit when reusing the analysis. This reading
does not establish priority or its absence for a specific numerical closure.
