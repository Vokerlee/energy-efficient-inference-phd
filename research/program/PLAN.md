# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive which capabilities can be removed from an accelerator for a class of tensor graphs, subject to accuracy, storage and deadline constraints.

## Current decision

- **Focus V2** · [V2-011](history/V2.md#v2-011). Derive which producer and consumer dependencies allow a joint storage reduction.
- **Known.** Pacing a fixed Wan burst transfers 2,560 B to a separate producer queue and saves no installed storage in the paired calendars. Retiring a raw address also requires space for its captured representation.
- **Next.** Evaluate a contract where computation changes when an operand is generated, and test the resulting complete path against the best fixed control.
- **Stop.** A new buffer placement with unchanged joint lifetimes and service cannot establish a capacity reduction.

## Questions for the defense

| Question | Current answer | Missing evidence |
|---|---|---|
| [V1 · Contribution](history/V1.md#v1-002) | Tight bounds for specific decision streams and representative graphs under two ordered budgets. | Derive the resource curves from graph structure. |
| [V2 · Unity](history/V2.md#v2-011) | The choice depends on creation, transfer and last-reader lifetimes on both sides of the interface. | Establish a useful creation-time change at matched quality and deadline. |
| [V3 · Prediction](history/V3.md#v3-002) | Some schedule-specific lower bounds match feasible schedules. | Freeze an architecture prediction before an independent test. |
| [V4 · Originality](history/V4.md#v4-001) | No priority claim for the overall framework. | Compare one precise guarantee with the closest method on the same domain. |
| [V5 · Application](history/V5.md#v5-001) | Separate observation can consume the entire benefit. | Derive a device choice and its failure region. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
