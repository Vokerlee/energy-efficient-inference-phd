# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Numerical and physical decision](ASSESSMENT.md#v2). Where does the producer order let us preserve more precision at the same traffic budget, and when can that harm the final receiver?
- **Known.** [The shared source result](../results.md#operand-residency) distinguishes early and late records. A [staged copy](../results.md#staged-operands) can remove the direct timing advantage. Neither alone selects what information to preserve.
- **Next.** Connect the marginal traffic of a precision choice to the combined error after the actual receiving operations. Give the compiler every legal order and distinguish a causal decision from hindsight.
- **Stop.** Require a general selection rule, an attaining schedule and a counterexample to local error ranking. Avoid another port or width sweep.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Arithmetic order can reverse the panel traffic decision. | Include the constraints on upstream delivery. |
| [V2 · Unity](ASSESSMENT.md#v2) | Shared inputs pin memory until the last sum starts. | Verify the actual producer and arithmetic contract. |
| [V3 · Prediction](ASSESSMENT.md#v3) | A staged copy preserves direct deadlines in the declared interface. | Validate release and contention outside the interface. |
| [V4 · Originality](ASSESSMENT.md#v4) | Common preparation couples the reader subspaces. | Distinguish the shared decision from offline coding. |
| [V5 · Application](ASSESSMENT.md#v5) | Source retention can outperform keeping every intermediate. | Justify a hardware change beyond the staged control. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
