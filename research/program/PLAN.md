# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive which capabilities can be removed from an accelerator for a class of tensor graphs, subject to accuracy, storage and deadline constraints.

## Current decision

- **Focus V1** · [V1-018](history/V1.md#v1-018). Find structure that admits a certified narrower exact state or a different replay layout.
- **Known.** A BF16 receiver can require 25 bits per lane across a cut. The fixed-slot C512 traffic screen requires at most 352 bytes per N128 partial with boundary-clipped patch reads.
- **Next.** Test an analytic certificate that uses actual weight or cross-row structure, then price the resulting state and service.
- **Stop.** The BF16 output width alone cannot justify a partial encoding.

## Questions for the defense

| Question | Current answer | Missing evidence |
|---|---|---|
| [V1 · Contribution](history/V1.md#v1-018) | An exact rounded receiver can force a wider partial than the physical replay break-even allows. | Identify structure that supports a compatible narrower encoding or a different service path. |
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
