# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive which capabilities can be removed from an accelerator for a class of tensor graphs, subject to accuracy, storage and deadline constraints.

## Current decision

- **Focus V1** · [V1-003](history/V1.md#v1-003). Derive family comparisons from the graph and its causal interface.
- **Known.** A causal restriction preserves feasibility if it also preserves output acceptance, deadlines and resource use. Zero-preserving independent channel groups give a controlled case.
- **Next.** Determine whether a concrete family changes the required device after admitting the strongest legal static route.
- **Stop.** A smaller graph, projection of exact references or cheaper local operation alone is insufficient to order shared-device requirements.

## Questions for the defense

| Question | Current answer | Missing evidence |
|---|---|---|
| [V1 · Contribution](history/V1.md#v1-003) | Causal restriction can remove graphs without comparing their cost curves. | Find physical families with a verified restriction or a sharp failure of one. |
| [V2 · Unity](history/V2.md#v2-037) | Common uncertainty before a cut determines the necessary state and the possible routes around it. | Map the condition to a priced finite implementation. |
| [V3 · Prediction](history/V3.md#v3-002) | Some schedule-specific lower bounds match feasible schedules. | Freeze an architecture prediction before an independent test. |
| [V4 · Originality](history/V4.md#v4-001) | No priority claim for the overall framework. | Compare one precise guarantee with the closest method on the same domain. |
| [V5 · Application](history/V5.md#v5-001) | Separate observation can consume the entire benefit. | Derive a device choice and its failure region. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
