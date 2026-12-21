# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Cumulative answer](ASSESSMENT.md#v2). Establish which graph obligations warrant a specialized device at matched quality and deadlines.
- **Known.** [Program construction and design](derivations/graph-to-precision-design.md) connect receiver tests to joint precision choices. The information required can change when a compiler or device changes the action available at the write.
- **Next.** Assess the scope of the design argument as a whole. Identify a meaningful class with justified receiver tests and distinguishable costs for changing the decoder, decision time or storage. Include compiler-only recovery.
- **Stop.** No additional packet variants or measurements without a domain-level decision that could change. A graph with binary operations need not have pairwise output obligations.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Conditional bounds and constructions exist. | Identify the central original result. |
| [V2 · Unity](ASSESSMENT.md#v2) | One causal execution must satisfy numerical and resource obligations. | Show which structural assumptions transfer to a domain. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Conditional failures and archive counterexamples exist. | Independently test a frozen consequence of the general rule. |
| [V4 · Originality](ASSESSMENT.md#v4) | Dissertation-level priority remains open. | Compare the precise central claim with the nearest framework. |
| [V5 · Application](ASSESSMENT.md#v5) | Several conditional device choices are available. | Price the proposed precision path against legal alternatives. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
