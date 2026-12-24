# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Architecture](ASSESSMENT.md#v5). Which matrix demands can a graph with overlapping, dynamically quantized windows actually generate?
- **Known.** [Causal placement](../results.md#causal-storage-after-a-graph-branch) prices unknown demand. [Spatial admission](../results.md#spatial-admission) changes with the mask of windows that require different codes.
- **Next.** Derive a common exact arithmetic contract for direct and transformed convolution. Establish which operations can be shared across differing quantizers and what a fixed compiler already achieves.
- **Stop.** Require a general bound that changes a hardware or compilation choice. Charge integer range, transforms, output service and any data-dependent decision.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Causal placements price information against hardware. | Derive the reachable requests of a graph. |
| [V2 · Unity](ASSESSMENT.md#v2) | Five cuts convert execution menus into a common device. | Derive admissible menus from the receiver. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Packet identity and the capacity threshold are checked. | Establish a useful causal choice on reachable inputs. |
| [V4 · Originality](ASSESSMENT.md#v4) | Pooled and additive store summaries lose the completion cost. | Isolate the schedule contribution at matched assumptions. |
| [V5 · Application](ASSESSMENT.md#v5) | Expansion and contraction give a conditional sector design. | Price stronger routes and justify intermediate codes. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
