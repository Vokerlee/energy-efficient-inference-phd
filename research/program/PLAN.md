# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V1** · [Cumulative answer](ASSESSMENT.md#v1). Determine when earlier publication changes final completion without prescribing an intermediate deadline.
- **Known.** The [SANA audit](../results.md#recomputable-data) rules out a hidden branch bit at this join. Its large conditional bank savings come from changing the feasible static schedule. The first useful row deadline is external to that comparison.
- **Next.** Derive the downstream demand for a partial tensor from the graph and shared resources. Compare a streaming reader with a reader that needs a complete reduction. Require the same final output contract and allow static fusion, recomputation and materialization. Apply the result to precision or placement choices only where it changes an optimum.
- **Stop.** Require a transferable condition for a change in final completion or a counterexample to inferring it from first-row timing. Do not select a convenient deadline or tune another SANA schedule.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | A shared input gives an observation threshold and an optimal scalar approximation. | Establish scope under physical placement. |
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
