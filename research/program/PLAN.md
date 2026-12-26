# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Can a shared input itself force storage after fusing an entire residual block?
- **Known.** [TAESD](../applications.md#taesd-residual-output) treated the skip as an independent operand. [Adaptive replay](../results.md#adaptive-spatial-replay) has an asymptotic price but its constants do not size the buffer.
- **Next.** Seek inputs identical to the quantized path yet visible through the identity branch. Derive when a later change can delay delivery. Freeze a test of the complete block and compare a shared ring against separate stores and paid repeat reads.
- **Stop.** If the actual skip erases these distinctions or the packet can retire early, withdraw the exclusion. Do not select another block. State which compiler controls avoid added hardware.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | The tighter endpoint sets the packet traffic law. | Derive constraints after fusion. |
| [V2 · Unity](ASSESSMENT.md#v2) | Adaptive reads obey the combined traffic law. | Obtain a finite shared-input bound. |
| [V3 · Prediction](ASSESSMENT.md#v3) | A decoder prediction survives skip and ReLU. | Bound transfer to correlated inputs. |
| [V4 · Originality](ASSESSMENT.md#v4) | Equal ranks and histograms do not fix traffic. | Test deployment after legal compiler rewrites. |
| [V5 · Application](ASSESSMENT.md#v5) | Adjacent reductions can reverse the ranking. | Establish a binding interface constraint. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
