# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive which capabilities can be removed from an accelerator for a class of tensor graphs, subject to accuracy, storage and deadline constraints.

## Current decision

- **Focus V5** · [V5-003](history/V5.md#v5-003). Distinguish cold bytes, program-ready weight contexts and live receiver state.
- **Known.** A local inverse wins the shared-link volume comparison after 44.8 tiles under the cold fill model. One active context can force four live accumulator vectors per independent tile when fills are amortized by cohorts.
- **Next.** Carry simultaneous numerical and physical obligations into a device decision that remains valid under stronger static schedules.
- **Stop.** Prepared weight residency does not establish one issue-ready context per cycle.

## Questions for the defense

| Question | Current answer | Missing evidence |
|---|---|---|
| [V1 · Contribution](history/V1.md#v1-003) | Causal restriction can remove graphs without comparing their cost curves. | Find physical families with a verified restriction or a sharp failure of one. |
| [V2 · Unity](history/V2.md#v2-039) | A change of basis connects minimum live state, update service and finite exactness. | Identify the architecture conditions that make this joint witness useful. |
| [V3 · Prediction](history/V3.md#v3-004) | Exact source prefix and full-service timings are available within fixed archived calendars. | Validate a robust joint choice at matched finite accuracy. |
| [V4 · Originality](history/V4.md#v4-001) | No priority claim for the overall framework. | Compare one precise guarantee with the closest method on the same domain. |
| [V5 · Application](history/V5.md#v5-003) | Cold fills and context residency separate regimes with different accumulator and throughput requirements. | Compare with real programmed-context service and late-output constraints. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
