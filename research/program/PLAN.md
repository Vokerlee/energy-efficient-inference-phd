# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Can a producer and its actual consumers use the [order advantage](derivations/producer-order-decision.md) without relocating the cost?
- **Known.** A bounded range of row choices determines [auxiliary traffic](../results.md#source-order-and-auxiliary-traffic) at a rounded convolution. Existing software can exploit it with two sweeps. The proof stops before residual addition.
- **Next.** Derive both orders across the normalization, convolution and residual boundaries. Check the [permitted input family](../results.md#fixed-histograms-in-a-raster), required output and surviving tensors. Compare the best legal compiler program, including reread, regeneration and output ordering, before proposing hardware.
- **Stop.** Withdraw the hardware claim if a live copy or existing order suffices. Withdraw the graph-level lower bound if the receiver or source domain erases the required distinctions. Do not select more layers to compensate for a failed premise.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | A row range fixes a traffic law. | Derive the permitted producer order. |
| [V2 · Unity](ASSESSMENT.md#v2) | A rounded window prices every one-visit order. | Test the required fused receiver. |
| [V3 · Prediction](ASSESSMENT.md#v3) | A different filter passed the frozen coefficient test. | Separate graph transfer from arithmetic checks. |
| [V4 · Originality](ASSESSMENT.md#v4) | Output semantics can replace a stencil residency assumption. | Compare graph schedules with the same freedoms. |
| [V5 · Application](ASSESSMENT.md#v5) | More boundary storage can save transfers. | Show an advantage across both neighbors. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
