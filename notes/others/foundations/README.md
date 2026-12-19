# Decision memory in tensor graphs

[Core and other topics](../../README.md)

**What information must survive the loss of an input?**

Compare the histories that can be distinguished by a legal continuation. Check which of their differences the remaining graph can expose.

Each title opens the PDF. The source contains the assumptions, derivation and scope.
Report links point to specific cases and comparisons. A related measurement alone cannot establish a general claim.

| Note | Source | Basis and supporting material |
|---|---|---|
| [A capacity bound for canonical release after a shared reduction](canonical-prefix-paired-placement.pdf) | [TeX](canonical-prefix-paired-placement.tex) | Analysis · bibliography |
| [Address observations and commitment deadlines for quantized operands](address-observations-and-commitment.pdf) | [TeX](address-observations-and-commitment.tex) | Analysis · bibliography · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/tree/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-18-overlap-rounding-support) · [record 2](https://github.com/Vokerlee/tensor-inference-experiments/tree/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-18-overlap-address-deadline) |
| [Allocation regret under a common prefix error budget](prefix-allocation-and-future-information.pdf) | [TeX](prefix-allocation-and-future-information.tex) | Analysis · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-18-sana-prefix-allocation/README.md) |
| [Certificates for a future consumer of a matrix operand](future-consumer-certificates.pdf) | [TeX](future-consumer-certificates.tex) | Analysis · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-18-future-consumer-admission/README.md) |
| [Comparing ambiguity under alternative convolution representations](paired-code-observations.pdf) | [TeX](paired-code-observations.tex) | Analysis · bibliography · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/tree/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-18-overlap-address-deadline) |
| [Conservative candidate admission with two finite roundings](two-roundings-and-early-credit.pdf) | [TeX](two-roundings-and-early-credit.tex) | Analysis · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-18-sana-finite-order/README.md) |
| [Deciding matrix error under late requests and ordered delivery](late-matrix-decisions.pdf) | [TeX](late-matrix-decisions.tex) | Proof · bibliography |
| [Early numerical credit and late values for centered normalization](centered-prefix-credit-and-retention.pdf) | [TeX](centered-prefix-credit-and-retention.tex) | Analysis · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-18-sana-single-panel-and-centered-receiver/README.md) |
| [Early reference credit by observing lanes or reordering panels](reorder-and-early-reference-credit.pdf) | [TeX](reorder-and-early-reference-credit.tex) | Analysis · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-18-sana-early-credit-sources/README.md) |
| [How much joint state does a single test of an accumulated vector require?](vector-accumulation-decision.pdf) | [TeX](vector-accumulation-decision.tex) | Proof · bibliography |
| [How much of a partial matrix result must survive to measure cancellation?](cancellation-at-a-stream-cut.pdf) | [TeX](cancellation-at-a-stream-cut.tex) | Proof |
| [How much safe low-precision work survives a memory limit?](safe-admission-coverage.pdf) | [TeX](safe-admission-coverage.tex) | Proof |
| [Memory for a downstream decision across successive cuts of a tensor graph](decision-memory-across-cuts.pdf) | [TeX](decision-memory-across-cuts.tex) | Proof |
| [Numerical feasibility and whole-panel retention](dual-budget-and-spill.pdf) | [TeX](dual-budget-and-spill.tex) | Analysis |
| [Reference intervals after a finite gated receiver](finite-gated-receiver-intervals.pdf) | [TeX](finite-gated-receiver-intervals.tex) | Analysis · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-18-sana-finite-gate-intervals/README.md) |
| [Resource prices for screening late-consumer decisions](priced-observation-and-retention.pdf) | [TeX](priced-observation-and-retention.tex) | Analysis |
| [Reversible quantized packets for a decision made after reuse](reversible-quantized-packets.pdf) | [TeX](reversible-quantized-packets.tex) | Analysis |
| [Reversible retention with direct access to a late narrow operand](reversible-late-access.pdf) | [TeX](reversible-late-access.tex) | Analysis |
| [Signed sketches of accumulated matrix-product error](signed-matrix-error-sketches.pdf) | [TeX](signed-matrix-error-sketches.tex) | Proof · bibliography |
| [The peak cost of waiting for an activation statistic](reveal-time-and-activation-peak.pdf) | [TeX](reveal-time-and-activation-peak.tex) | Analysis |
| [Two precision scales for a decision on a discrete matrix product](two-resolutions-of-matrix-decisions.pdf) | [TeX](two-resolutions-of-matrix-decisions.tex) | Proof |
| [Updating bounds for committed activation panels](repricing-committed-silu-errors.pdf) | [TeX](repricing-committed-silu-errors.tex) | Analysis · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-18-ltx-repriced-retention/README.md) |
| [Weight-aligned pilots for an RMS admission decision](receiver-aligned-rms-pilots.pdf) | [TeX](receiver-aligned-rms-pilots.tex) | Analysis · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-18-weight-aligned-pilot-cut/README.md) · [record 2](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-18-rms-conditional-pilot-cut/README.md) |
| [What a fixed activation code and a forward result determine](fixed-code-and-late-query.pdf) | [TeX](fixed-code-and-late-query.tex) | Analysis |
| [What can a late precision decision recover?](late-choice-and-layout-information.pdf) | [TeX](late-choice-and-layout-information.tex) | Analysis |
| [What can be discarded from an activation shared by two matrix products?](shared-activation-forward-backward.pdf) | [TeX](shared-activation-forward-backward.tex) | Analysis · bibliography · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-18-shared-activation-late-gradient/README.md) |
| [What must survive quantization for a decision after a graph join?](shared-decision-graph.pdf) | [TeX](shared-decision-graph.tex) | Proof |
| [When local decision summaries compose and when reduction order costs memory](ordered-decisions-and-streaming-sums.pdf) | [TeX](ordered-decisions-and-streaming-sums.tex) | Proof · bibliography |
| [Which past errors can change a future matrix decision?](decision-versus-reconstruction.pdf) | [TeX](decision-versus-reconstruction.tex) | Proof |
