# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V1** · [Contribution](ASSESSMENT.md#v1). Can the fixed-width floating-point return preserve the integer contract without duplicating every wide product?
- **Known.** [The compiler control](../results.md#when-the-compiler-absorbs-the-burst) relies on exact returned digits. [The schedule](../results.md#a-four-destination-inverse) has little headroom.
- **Next.** Derive a joint limit on exceptions across related matrix inputs before issuing any dot. Compare a static worst-case split with a certified dynamic choice.
- **Stop.** Require a proof for all legal inputs and price the exceptional work, observation and return path. No assumption that the existing hardware accepts wider weights.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Causal placements price information against hardware. | Derive the reachable requests of a graph. |
| [V2 · Unity](ASSESSMENT.md#v2) | Receiver label partitions determine common layouts. | Price the alternatives to immediate service. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Packet identity and the capacity threshold are checked. | Establish a useful causal choice on reachable inputs. |
| [V4 · Originality](ASSESSMENT.md#v4) | Exact digit recovery has a sharp separated cost. | Test joint alternatives and the hardware interpretation. |
| [V5 · Application](ASSESSMENT.md#v5) | Two-context spatial buffering has a sharp service bound. | Price numerical support and readiness. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
