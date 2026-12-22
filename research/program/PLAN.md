# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Cumulative answer](ASSESSMENT.md#v2). Determine when unresolved branches require distinct data at the final receiver.
- **Known.** [Score observations](../results.md#score-observations) limit how quickly a maximum can be resolved. The placement cost assumes independent blocks and exact recovery. A near tie in scores need not imply a small difference in the selected output.
- **Next.** For a shared matrix input, compare a selected block with a downstream operation that makes competing branches agree near a tie. Derive when the receiver tolerance removes a storage or transfer requirement and when the same score ambiguity still forces it.
- **Stop.** Require a graph condition changing the feasible execution or a counterexample to the proposed reduction. Do not substitute score error or an arbitrary tolerance for the final output test.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | A one-cut placement and selection law is constructive. | Establish its scope and distinct contribution. |
| [V2 · Unity](ASSESSMENT.md#v2) | One causal execution must satisfy numerical and resource obligations. | Show which structural assumptions transfer to a domain. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Conditional failures and archive counterexamples exist. | Independently test a frozen consequence of the general rule. |
| [V4 · Originality](ASSESSMENT.md#v4) | Fixed-set placement reduces to caching and joint storage. | Distinguish the graph-dependent rule from search bounds. |
| [V5 · Application](ASSESSMENT.md#v5) | Several conditional device choices are available. | Price the proposed precision path against legal alternatives. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
