# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V3** · [Prediction](ASSESSMENT.md#v3). Can the interaction argument predict a useful placement when scores and values have a shared source?
- **Known.** [The placement law](../results.md#final-interactions) separates complete and split pairs. A freely movable projection or a common input can destroy that result.
- **Next.** Derive a prediction in actual token or channel coordinates for a complete normalized context path. Fix the test before checking independent coefficients. Compare against paired production, local recomputation and the cost of changing layout.
- **Stop.** Do not count projected fields as independent by default. Keep a failure if the trained readout erases the sensitivity or the upstream placement dominates.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Final interactions bound arbitrary messages. | Derive a decision for a common source. |
| [V2 · Unity](ASSESSMENT.md#v2) | Product and normalized output share a bit bound. | Test actual private inputs. |
| [V3 · Prediction](ASSESSMENT.md#v3) | A decoder prediction survives skip and ReLU. | Bound transfer to correlated inputs. |
| [V4 · Originality](ASSESSMENT.md#v4) | A rank test prices fused outputs in bits. | Test a shared producer. |
| [V5 · Application](ASSESSMENT.md#v5) | A code narrows a verified line reservation. | Find a binding resource after fusion. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
