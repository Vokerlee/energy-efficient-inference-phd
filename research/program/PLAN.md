# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V1** · [Contribution](ASSESSMENT.md#v1). Can a single reversible record expose every needed quantized answer through a short field?
- **Known.** [The whole block](../applications.md#taesd-shared-input) trades 84,224 bytes against wider first taps. The raw skip record is 128 bytes. The separate first-convolution record is 41 bytes.
- **Next.** Derive an exact criterion for a fixed first field and lossless second read. Construct a bounded-group code or show which requirement fails. Compare raw reuse, separate quantization and ordinary packing with the same input alphabet.
- **Stop.** A shorter logical operand alone does not establish a physical gain. Keep the compiler result if line service or decoding eliminates the case for hardware.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | The tighter endpoint sets the packet traffic law. | Derive constraints after fusion. |
| [V2 · Unity](ASSESSMENT.md#v2) | Shared-input delays force storage. | Synthesize a common code. |
| [V3 · Prediction](ASSESSMENT.md#v3) | A decoder prediction survives skip and ReLU. | Bound transfer to correlated inputs. |
| [V4 · Originality](ASSESSMENT.md#v4) | Equal ranks and histograms do not fix traffic. | Test deployment after legal compiler rewrites. |
| [V5 · Application](ASSESSMENT.md#v5) | One residual input excludes 84 KiB. | Compare exact designs at equal service. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
