# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive which capabilities can be removed from an accelerator for a class of tensor graphs, subject to accuracy, storage and deadline constraints.

## Current decision

- **Focus V1** · [V1-016](history/V1.md#v1-016). Determine when recomputation can replace retained state under the same reader and resource budgets.
- **Known.** Exact SDXL replay from before resize reduces the activation fetch, but cold whole-tile reuse cannot amortize weights within the C512 partial-state budget.
- **Next.** Derive a reusable criterion for the next firing granularity or identify a stronger obstruction.
- **Stop.** A smaller exact seed does not by itself establish a faster or lower-traffic collective schedule.

## Questions for the defense

| Question | Current answer | Missing evidence |
|---|---|---|
| [V1 · Contribution](history/V1.md#v1-016) | Exact replay from a smaller SDXL cut can be blocked by the simultaneous state needed to amortize weight fetches. | Determine whether finer replay changes the capacity, transfer and timing certificate. |
| [V2 · Unity](history/V2.md#v2-054) | A change of numeric representation can eliminate an observation order restriction while preserving an exact receiver. | Price the resulting transitions and release service. |
| [V3 · Prediction](history/V3.md#v3-007) | Existing normalizers require a separate check of inverse accuracy, actual reader obligations and availability. | Verify a full independent device-relevant schedule. |
| [V4 · Originality](history/V4.md#v4-002) | The chronological rank is classical. Finite budgets require the reachable output geometry and physically feasible transitions. | Establish originality of a joint selection or construction result. |
| [V5 · Application](history/V5.md#v5-006) | Existing reads can supply an exact residue if both K placement and bank windows permit it. | Price the producer layout and metadata on a real competing route. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
