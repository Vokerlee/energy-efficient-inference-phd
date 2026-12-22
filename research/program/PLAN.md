# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Cumulative answer](ASSESSMENT.md#v2). When does a causal precision choice improve guaranteed completion over the best static plan for the same graph?
- **Known.** [Final completion](../results.md#final-completion) compares plans selected with graph knowledge. The [shared producer](../results.md#shared-matrix-producer) limits what a controller can know before discarding data.
- **Next.** Separate variation known to the compiler from variation observable only on the current input. Require joint output accuracy and timing for the same input. Charge observation, conversion, storage and service. Allow static fusion, replay and materialization.
- **Stop.** Give a structural separation or an equivalence with static choice. Reject gains that require future information, unattainable workloads or an imposed first-row deadline.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Shared inputs limit observation. Downstream paths can certify or exclude a final gain. | Establish scope under physical placement. |
| [V2 · Unity](ASSESSMENT.md#v2) | Joint final errors can determine the cost of one branch bit. | Justify the attainable joint inputs and observation cost. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Conditional failures and archive counterexamples exist. | Independently test a frozen consequence of the general rule. |
| [V4 · Originality](ASSESSMENT.md#v4) | Fixed-set placement reduces to caching and joint storage. | Distinguish the graph-dependent rule from search bounds. |
| [V5 · Application](ASSESSMENT.md#v5) | A resident gate rules out one signal proposal. A bank can admit another schedule. | Derive the downstream requirement and compare complete paths. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
