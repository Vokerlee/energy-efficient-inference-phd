# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V3** · [Prediction](ASSESSMENT.md#v3). Does any need for dynamic protection survive a weight-aware compiler on the intended edge workload?
- **Known.** [Shared inputs](../results.md#graph-sharing-and-exceptional-returns) can force an exact information trade at fixed weights. [The map](SYNTHESIS.md#which-costs-can-share-a-budget) separates it from queue and storage conditions.
- **Next.** Before running a model, certify columns from the retained weights and legal input bounds. Compare integer returns and the same binary32 contract. Derive which decisions can change and whether their cost fits the available margin.
- **Stop.** If the static proof discharges all reachable demands, keep the static path. If only shape data exist, state the gap. A failed sufficient test alone never proves a need for control.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | A shared source yields an exact price of early selection. | Determine the useful regime under real weights. |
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
