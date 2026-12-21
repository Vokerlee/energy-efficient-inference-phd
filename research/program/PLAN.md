# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Cumulative answer](ASSESSMENT.md#v2). Establish which graph obligations warrant a specialized device at matched quality and deadlines.
- **Known.** [Gated products](../results.md#precision-before-a-gate) can require information before narrowing. [Correction directions](../results.md#observations-and-corrections) set a floor on what that information can repair. Additional actions and observations may complement or replace one another.
- **Next.** Decide whether a physically available observation and correction change the same downstream loss. Use one fixed target and causal policy classes. Check whether even complete information can meet the target before pursuing better statistics.
- **Stop.** A local change of norm, unmatched model scores or an unrestricted lookup on unique samples cannot decide this question. No further scalar gate variants.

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
