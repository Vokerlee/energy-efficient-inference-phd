# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V4** · [Originality](ASSESSMENT.md#v4). Can input saturation be handled exactly without repeating the full expansion?
- **Known.** [One programmable bias](../applications.md#service-through-the-second-projection) suffices for a linear shift and fails after clipping. Real-valued [routes](../results.md#fixed-and-adaptive-corrections) need not be cheap hardware masks.
- **Next.** Derive a realizable correction rule and a converse against arbitrary early predictions, reordering and ordinary bias changes. Price state, retargeting and fallback at the same accumulator.
- **Stop.** Prefer software if grouping already meets the deadline. Identify where a resource advantage survives a stronger compiler or fails.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Unknown queries force disclosure. | Price the physical schedule. |
| [V2 · Unity](ASSESSMENT.md#v2) | A reply can remove the interaction. | Price the state across it. |
| [V3 · Prediction](ASSESSMENT.md#v3) | The next projection absorbs the update. | Test a change at fixed owners. |
| [V4 · Originality](ASSESSMENT.md#v4) | Arbitrary early products admit a rank bound. | Price legal regrouping. |
| [V5 · Application](ASSESSMENT.md#v5) | An ordinary bias can attain the service bound. | Price saturation and early slots. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
