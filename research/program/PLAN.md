# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive which capabilities can be removed from an accelerator for a class of tensor graphs, subject to accuracy, storage and deadline constraints.

## Current decision

- **Focus V2** · [V2-034](history/V2.md#v2-034). Use common deadline and storage thresholds to compare software and hardware alternatives.
- **Known.** Five early panels miss the SANA work-only deadline by at least 784 ticks once the ordered last-panel tail is charged. Release, programming and output-latency levers share that threshold.
- **Next.** Decide whether any existing alternative pays those improvements in one schedule, then extract a general architecture prediction that can be independently falsified.
- **Stop.** A positive work margin obtained from different traces does not establish a feasible combined placement.

## Questions for the defense

| Question | Current answer | Missing evidence |
|---|---|---|
| [V1 · Contribution](history/V1.md#v1-002) | Tight bounds for specific decision streams and representative graphs under two ordered budgets. | Derive the resource curves from graph structure. |
| [V2 · Unity](history/V2.md#v2-034) | Upstream release, matrix service and state width can offset a common deadline deficit. | Construct or reject a joint physical route. |
| [V3 · Prediction](history/V3.md#v3-002) | Some schedule-specific lower bounds match feasible schedules. | Freeze an architecture prediction before an independent test. |
| [V4 · Originality](history/V4.md#v4-001) | No priority claim for the overall framework. | Compare one precise guarantee with the closest method on the same domain. |
| [V5 · Application](history/V5.md#v5-001) | Separate observation can consume the entire benefit. | Derive a device choice and its failure region. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
