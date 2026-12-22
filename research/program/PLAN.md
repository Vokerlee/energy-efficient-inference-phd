# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Cumulative answer](ASSESSMENT.md#v2). When is a precision feedback path necessary after the compiler may move computations across the cut?
- **Known.** [Feedback](../results.md#precision-feedback) has an exact service cost on a serial cut with wide independent packets. [Final completion](../results.md#final-completion) can reduce or erase a local saving.
- **Next.** Derive from the shared producer which reader demands can coexist with the same refinements. Compare sending a request with recovering the decision where the refinements reside, moving the computation or prefetching before the decision.
- **Stop.** Require a graph-level condition for a surviving advantage or a constructive elimination of feedback at matched quality, storage and completion. Do not tune a request code on the example.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Shared inputs limit observation. Downstream paths can certify or exclude a final gain. | Establish scope under physical placement. |
| [V2 · Unity](ASSESSMENT.md#v2) | Joint final errors can price feedback for precision. | Establish mandatory service after placement and overlap. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Conditional failures and archive counterexamples exist. | Independently test a frozen consequence of the general rule. |
| [V4 · Originality](ASSESSMENT.md#v4) | Fixed-set placement reduces to caching and joint storage. | Distinguish the graph-dependent rule from search bounds. |
| [V5 · Application](ASSESSMENT.md#v5) | A resident gate rules out one signal proposal. A bank can admit another schedule. | Derive the downstream requirement and compare complete paths. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
