# Method and apparatus for efficient winograd convolution

- Citation key: `lg2021efficientwinograd`.
- Authors: LG Electronics Inc..
- Source: [primary technical disclosure](https://patents.google.com/patent/KR20210100855A/en).
- Publication: KR20210100855A, published2021-08-18, original assignee LG Electronics Inc.; inventors listed in Korean in the source.
- Reviewed:2026-12-01. Focused technical reading of the English machine translation around Figs.8–13 and equations10–14; technical comparison only.

## Mechanism and comparison boundary

Describes quantization of transformed activations, kernels and outputs
using scales/zero points, with quantization-aware training to maintain a
low-bit datapath. The Fig.13 architecture includes a banked shared
convolution buffer. Its discussion uses transformed-distribution symmetry
to simplify offset handling; that observation is not an algebraic guarantee
that an arbitrary current input has a zero correction.

This is prior art for combining affine Winograd encoding, low-bit hardware
and banked buffering. Prepared QAT differs from an exact, current-row
representability guard applied to already encoded inputs. Compare numerical
contracts, actual corrections, scales, buffer ports and task quality before
claiming a distinction. Reading is limited by the translated text and
image-encoded formulas; no circuit or result was reproduced. This review
makes no legal assessment.
