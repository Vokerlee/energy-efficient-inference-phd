# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive which capabilities can be removed from an accelerator for a class of tensor graphs, subject to accuracy, storage and deadline constraints.

## Current decision

- **Focus V2** · [V2-117](history/V2.md#v2-117). Determine how the structured phase result scales with rounding step and which reader tolerances can eliminate its tag.
- **Known.** The exact scaled integer F(2,3) basis reduces the separately rounded reference to one necessary phase bit per lane and a single-corner correction.
- **Next.** Derive the reachable paired kernels for additional practical dyadic steps, then compare phase transport and a tolerance-certified untagged route under the same return constraints.
- **Stop.** A wider family claim requires reachable witness residues or an explicit bound. A modeled timing window does not establish a hardware tap.

## Questions for the defense

| Question | Current answer | Missing evidence |
|---|---|---|
| [V1 · Contribution](history/V1.md#v1-028) | Exact device-choice conditions distinguish command partitioning from internal publication after pricing producer and receiver overhead. | Identify the cross-graph result and the limits of originality. |
| [V2 · Unity](history/V2.md#v2-117) | A bilinear transform restricts the phase a fused return loses, and the correction has structured spatial support. | Establish how much of the restriction survives a changed rounding step or downstream tolerance. |
| [V3 · Prediction](history/V3.md#v3-007) | Existing normalizers require a separate check of inverse accuracy, actual reader obligations and availability. | Verify a full independent device-relevant schedule. |
| [V4 · Originality](history/V4.md#v4-018) | Joint numeric and service certificates give a single-tile construction and explain when late metadata loses its net benefit. | Reconcile contribution scope with existing fusion and test the strongest predictive claim. |
| [V5 · Application](history/V5.md#v5-006) | Existing reads can supply an exact residue if both K placement and bank windows permit it. | Price the producer layout and metadata on a real competing route. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
