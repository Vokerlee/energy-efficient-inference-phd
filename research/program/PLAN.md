# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive which capabilities can be removed from an accelerator for a class of tensor graphs, subject to accuracy, storage and deadline constraints.

## Current decision

- **Focus V2** · [V2-035](history/V2.md#v2-035). Find a change to the cross-barrier state that preserves the receiver while altering a real hardware constraint.
- **Known.** In the SDXL independent control a faster local reader removes work but not time. Whole-map exact shortcut representations force a backing-transfer floor despite arbitrary retention placement.
- **Next.** Compare representation and dependency changes across barriers with known distinct structure, and concentrate on one contribution that survives the best exact static control.
- **Stop.** A tile-local quota cannot be installed repeatedly across a global barrier. A receiver change must have its own numerical contract.

## Questions for the defense

| Question | Current answer | Missing evidence |
|---|---|---|
| [V1 · Contribution](history/V1.md#v1-002) | Tight bounds for specific decision streams and representative graphs under two ordered budgets. | Derive the resource curves from graph structure. |
| [V2 · Unity](history/V2.md#v2-035) | Compulsory live state can rule out a local hardware change across distinct graphs. | Find an exact or certified change of sufficient state. |
| [V3 · Prediction](history/V3.md#v3-002) | Some schedule-specific lower bounds match feasible schedules. | Freeze an architecture prediction before an independent test. |
| [V4 · Originality](history/V4.md#v4-001) | No priority claim for the overall framework. | Compare one precise guarantee with the closest method on the same domain. |
| [V5 · Application](history/V5.md#v5-001) | Separate observation can consume the entire benefit. | Derive a device choice and its failure region. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
