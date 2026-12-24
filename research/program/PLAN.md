# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Does the complete graph permit the ordinary placement that ties the best post-reduction service?
- **Known.** [Finite service](../results.md#finite-service-after-a-reduction) prices a ready cut. [Persistent values](../results.md#permanent-slots-and-live-copies) determine the flexibility and copy cost for fixed lifetimes.
- **Next.** Derive a joint condition on the producer, shared live branches and the consumer. Compare fixed placement and readable paths with changing bank roles under the same port and representation budget.
- **Stop.** Require a specific architectural distinction or a proof of equivalence for a graph family. Repeating the projection with more sizes cannot answer this question.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Two exact bank thresholds hold on the same phased graph. | Establish which graphs actually require the handover. |
| [V2 · Unity](ASSESSMENT.md#v2) | A compiler for one common event prices shared values and replay. | Verify finite resources and legal precision choices. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Predicted panel times match. Ordinary placement can tie. | Test the producer constraint and distinguish physical routes. |
| [V4 · Originality](ASSESSMENT.md#v4) | Pooled and additive store summaries lose the completion cost. | Isolate the schedule contribution at matched assumptions. |
| [V5 · Application](ASSESSMENT.md#v5) | Lifetimes determine actual flexible slots and copy costs. | Bound the full producer and consumer across legal schedules. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
