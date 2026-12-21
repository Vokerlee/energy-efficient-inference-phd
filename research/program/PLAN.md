# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive which capabilities can be removed from an accelerator for a class of tensor graphs, subject to accuracy, storage and deadline constraints.

## Current decision

- **Focus V1** · [V1-004](history/V1.md#v1-004). Minimize early control information for a feasible exact checkpoint.
- **Known.** For nested receiver modes the minimum descriptor is the covering number of wide-row assignments by feasible layouts. Pairwise compatibility alone can undercount it.
- **Next.** Decide whether a useful descriptor can be produced from observations the compiler or device actually gets before the write.
- **Stop.** A compact code for a mode assignment has no benefit if its producer receives the required facts after the deadline.

## Questions for the defense

| Question | Current answer | Missing evidence |
|---|---|---|
| [V1 · Contribution](history/V1.md#v1-004) | The early-mode descriptor and checkpoint size form an exact combinatorial tradeoff in a nested family. | Show control facts become available in time on a representative device. |
| [V2 · Unity](history/V2.md#v2-044) | Late operand congruence can halve the exact record at unchanged extrema. | Identify which real interfaces can supply and exploit the format guarantee. |
| [V3 · Prediction](history/V3.md#v3-004) | Exact source prefix and full-service timings are available within fixed archived calendars. | Validate a robust joint choice at matched finite accuracy. |
| [V4 · Originality](history/V4.md#v4-002) | The chronological rank is classical. Finite budgets require the reachable output geometry and physically feasible transitions. | Establish originality of a joint selection or construction result. |
| [V5 · Application](history/V5.md#v5-004) | Timely format disclosure can make an exact checkpoint feasible within fewer physical slots. | Identify devices and graphs where existing control and packing cannot already achieve it. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
