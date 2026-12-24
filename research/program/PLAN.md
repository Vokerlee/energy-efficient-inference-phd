# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Can a wide weight path realize the remaining service opportunity in video filtering?
- **Known.** [Exact digit costs](../results.md#exact-filtering-at-a-fixed-operand-width) change the rank comparison. [Geometry](../applications.md#narrow-filtering) leaves a conditional gap for 512 complete tiles.
- **Next.** Construct a legal schedule or exclude it using staging memory, address order, input preparation, inverse arithmetic and weight programming. Compare with packed direct and alternative compiler schedules.
- **Stop.** Require a hardware decision at an explicit service threshold. Do not equate aggregate work or synthetic arithmetic checks with device latency or video quality.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Causal placements price information against hardware. | Derive the reachable requests of a graph. |
| [V2 · Unity](ASSESSMENT.md#v2) | Five cuts convert execution menus into a common device. | Derive admissible menus from the receiver. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Packet identity and the capacity threshold are checked. | Establish a useful causal choice on reachable inputs. |
| [V4 · Originality](ASSESSMENT.md#v4) | Exact digit recovery has a sharp separated cost. | Test joint alternatives and the hardware interpretation. |
| [V5 · Application](ASSESSMENT.md#v5) | The window response rank gives an exact shared grid. | Price narrow operands and all receiver service. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
