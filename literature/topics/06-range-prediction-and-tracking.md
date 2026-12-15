# 06 — Activation-range prediction and tracking

[`fournarakis2021hindsight`](../papers/2021-fournarakis-in-hindsight.md): Past ranges enable immediate current quantization; accumulator statistics update the next iteration. Separate this lagged predictor from a current-input certificate.

[`torreshuitzil2013extrema`](../papers/2013-torres-huitzil-extrema-hardware.md): Include pipelined HGW hardware as an observation baseline; preserve its storage and memory-interface assumptions.

[`lemire2006extrema`](../papers/2006-lemire-running-extrema.md): Compare window observers against incremental extrema; distinguish complete-stream work from a per-input hardware deadline.

[`sadi2024onlinefp8`](../papers/2024-sadi-online-fp8-bias.md): A concrete comparator for the observation interface; see the canonical review for its estimation horizon and acquisition mechanism.

[Adaptive sigma-delta](../papers/2001-aldajani-adaptive-sigma-delta.md)
distinguishes quantizer-input range from the external source range.

[Feature hashing v5](../papers/2010-weinberger-feature-hashing.md) gives
sparse probabilistic norm estimates; corrected concentration has input restrictions.

[AMS](../papers/1999-alon-frequency-moments.md) supplies classical signed
norm counters; probabilistic estimation differs from a sure lower bound.

Additional comparator: [jiang2026scalestatefeedback](../papers/2026-jiang-scale-state-feedback.md) — State/scale feedback, exposure controls and functional loss; persistent scales use calibration.

Additional comparator: [nistdlmfinterpolation](../papers/nist-dlmf-lagrange-interpolation.md) — Classical interpolation weights and conditional derivative remainder.

Additional comparator: [bhatia2000variance](../papers/2000-bhatia-davis-variance.md) — Known range/mean variance bound; distinguish retained moments, population weights and conservative finite arithmetic.

Additional comparator: [chan1983variance](../papers/1983-chan-sample-variance.md) — Established pairwise/shifted variance algorithms; unweighted source results need a separate weighted finite contract.

Additional comparator: [anonymous2026attentionsigmadelta](../papers/2026-anonymous-attention-sigma-delta.md) — Disclosure abstract: fixed-scale tile quantization and tile-shaped error feedback; proof unread.

Additional comparator: [6Bit-Diffusion](../papers/2026-su-sixbit-diffusion.md) — Calibrated previous-block-change predictor, live NVFP4/INT8 routing, outlier refresh and residual caching.

Reviewed: **2026-11-08**. Four new full-text focused notes, one pending
competitor record, and official scaling documentation.

## Established mechanisms and the open comparison

Prediction is already part of numerical-format research:
[Autoflex](../papers/2017-koster-flexpoint.md) uses bounded history;
[ScalePredictor](../papers/2026-li-scale-predictor.md) uses shallow features to
predict deeper scales. [MixQ](../papers/2024-chen-mixq.md) is an important
online-prediction competitor still awaiting full-text assessment here.

NVIDIA's [delayed-scaling documentation](https://docs.nvidia.com/deeplearning/transformer-engine/features/low_precision_training/fp8_delayed_scaling/fp8_delayed_scaling.html)
describes historical amax-based scaling and contrasts it with current scaling.
This is existing software/library practice, primarily documented for training;
it does not establish our desired autonomous inference controller.

The research question is narrower: can a cheap causal predictor replace enough
measurement/conversion overhead while preserving final inference quality on
fixed-size hardware?

## Candidate information sources

| Available information | Possible use | Limitation |
|---|---|---|
| Previous blocks of the same operator | Track changing range | Block order may lack correlation |
| Earlier observations of the same layer | Persistent estimate | Requests can change distribution |
| Producer/shallow-layer statistics | Predict later ranges | Predictor may need model-specific calibration |
| Known iteration or timestep | Condition a policy | Does not reveal future activations |
| Current values already buffered | Measure a range | Buffering/access is not free |

[FP8 formats](../papers/2022-micikevicius-fp8-formats.md) provide a
representation baseline. A scale's dynamic range, update rule, and observation
history are separate design choices.

## Causal execution contract

Let h_t contain only state available before block t is quantized:

```text
range_t = predict(h_t, available_side_information_t)
q_t = quantize(x_t, range_t)
h_(t+1) = update(h_t, observations_collected_from_x_t)
```

This is a proposed experimental contract. If observing all of x_t is needed to
choose range_t, the design must first buffer/scan it or label that measurement
as a different baseline.

Detecting overflow after casting does not recover information already lost.
A fallback requires the original values or a valid way to regenerate them;
include retention, replay, and downstream synchronization costs.

## Algorithms to compare

Start with previous maximum, a bounded rolling maximum, and exponential
smoothing. Then consider fast upward/slow downward updates, trend/headroom
estimates, fixed-bin tail counts, and a small learned predictor.

These are comparison candidates, not proposed novel algorithms. Quantile
summaries such as [t-digest](../papers/2019-dunning-t-digest.md) can serve as
software references, but should not be assumed cheap enough for a hardware
critical path.

For each method define state size, arithmetic width, updates per element/block,
initialization, reset conditions, and scale-change behavior. Quantized state
updates should be tested as part of the numerical algorithm.

## Evaluation that distinguishes useful prediction

Test steady distributions, abrupt transitions, rare large values, alternating
inputs, and realistic model sequences. Keep the deployment block order fixed.

Record:

- range underestimation and clipping, weighted by affected computation;
- excess headroom and lost effective precision;
- fallback/replay rate and physical overhead;
- state and detector traffic;
- complete-network task quality and energy estimates.

Prediction error alone is insufficient: an overestimate can avoid clipping but
still degrade precision, and a rare underestimate can have a disproportionate
effect. Compare against fixed calibration and fully charged current-block
measurement, not only an ideal oracle.

## Hardware and research limits

Per-layer or per-channel history is easier to describe than to provision:
count all live states and their access bandwidth. Reusing one prediction across
several physical operations changes decision granularity and needs evaluation.

No current source proves the best predictor for our chip or a novel smoothing
rule. Training-history mechanisms and model-specific image predictors are
transfer candidates, not inference guarantees.

## Measured range, predicted sensitivity, and residual error

Supplement reviewed **2026-11-14**. These additional baselines use different
signals and should not all be described as range predictors:

| Source | Signal and action | Cost to charge |
|---|---|---|
| [NAWQ-SR](../papers/2023-venieris-nawq-sr.md) | Current min/max updates a prepared layer's scale/zero point | Tensor capture, scan, conversion |
| [CADyQ](../papers/2022-hong-cadyq.md) | Feature deviation and image gradients select precision | Statistics, learned selector, training |
| [ResQ](../papers/2023-abati-resq.md) | Current residual quantization error and weight norm select precision | Candidate error evaluation, history, reconstruction |

Temporal residuals can have different ranges from original activations.
Compare a range-history predictor against these mechanisms without giving it
reference activations from an unmodified future pass. Test changes in scene,
request, timestep, and residual reconstruction state separately.

## Temporal reuse is not a free range predictor

Supplement reviewed **2026-11-14**. [Ditto](../papers/2025-kim-ditto.md)
uses measured current differences and stored history. [EXION](../papers/2025-heo-exion.md)
uses dense refresh iterations to prepare reuse decisions. [SQ-DM](../papers/2025-fan-sq-dm.md)
detects channel sparsity at runtime under prepared quantization choices.
[Cambricon-D](../papers/2024-kong-cambricon-d.md) is a pending full-text lead.

For a proposed history-based policy, define whether history stores original,
quantized, or reconstructed values and how it is reset. Include history reads,
writes, subtraction, refresh, and recovery. Test the policy on its own evolving
state; an unmodified reference trajectory supplies unavailable information.

## Surrogate-based output-range estimation

Supplement reviewed **2026-11-15**. [Probabilistic dynamic quantization](../papers/2025-santini-probabilistic-quantization.md)
already estimates output moments before full output observation and subsamples
input patches to trade observation work against quality. Its trained-weight
surrogate and calibrated coverage parameters limit claims of calibration-free
range prediction.

## Search record

Web searches on **2026-11-08** covered ScalePredictor, MixQ online prediction,
Flexpoint/Autoflex, FP8 formats, streaming quantiles, and NVIDIA delayed/current
scaling. Full-text focus and pending status are recorded per paper.
The current official documentation was checked after an older URL failed.

This is a targeted review. MixQ full-text verification, broader nonstationary
streaming methods, and model-specific hardware cost evaluation remain open.
No prediction policy has been implemented or validated.

## Historical scales and retained residuals are established

Supplement reviewed **2026-11-22**. [Transformer Engine delayed scaling](../papers/2026-nvidia-delayed-scaling.md)
records current maxima for later casts; accepted clipping is part of its
numerical behavior. An overflow check alone does not establish equivalence to
current-scale rounding, since an oversized scale can change reconstructed values.

[Sigma-Delta networks](../papers/2016-oconnor-sigma-delta.md) provide older
stateful quantized-difference mechanisms. Separate residual/state invariants
from whole-network quality and from an affordable hardware schedule.

Supplement reviewed **2026-11-23**: the English abstract of
[Tsubone et al.](../papers/2024-tsubone-training-data-noise-shaping.md) describes
training-data-dependent weight error redistribution. This adds a comparator
for adaptive noise-shaping claims; its full method remains a reading dependency.
Prepared weight correction and causal live activation feedback are distinct.

Reviewed **2026-12-01**. [Chiplet aware adaptable quantization](../papers/2024-sheikh-chiplet-adaptable-quantization.md): Producer-side previous-statistic quantization is existing hardware disclosure. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-01**. [QBasicVSR: Temporal Awareness Adaptation Quantization for Video Super-Resolution](../papers/2025-zhang-qbasicvsr.md): Temporal bit adaptation mixes runtime decisions and calibrated layer factors. Reading scope and limits are stated in the canonical review.


## Calibrated scaling and live approximate-MAC modes — 2026-12-02

[AEMAC](../papers/2026-liu-aemac.md) combines online magnitude dispatch and fixed bias injection with offline-prepared scales/thresholds. Distinguish current-mode selection from autonomous range adaptation; the uniform-error mixture is conditional, not a general output-quality guarantee.

[batcher1968sorting](../papers/1968-batcher-sorting-networks.md): Static comparator networks for bounded statistics ordering; compare width, routing and state, not only node count. See the canonical review for reading scope and transfer limits.

- Refreshed 2026-12-05: [Adaptive Precision Floating-Point Arithmetic and Fast Robust Geometric Predicates](../papers/1997-shewchuk-adaptive-predicates.md). Adaptive filtering/refinement prior; inspected scope and neural-hardware limitations recorded explicitly.

- Refreshed 2026-12-05: [Interval arithmetic yields efficient dynamic filters for computational geometry](../papers/2001-bronnimann-interval-filters.md). Adaptive filtering/refinement prior; inspected scope and neural-hardware limitations recorded explicitly.

- [hong2025adaptiveadc](../papers/2025-hong-adaptive-adc.md): Software Lloyd–Max preparation, programmed thresholds and paired-ADC boundary refinement; no current-block update loop demonstrated.

- Hardware monitoring comparator: [Padaki2014](../papers/2014-padaki-hardware-range-monitor.md), reviewed2026-12-06.

- [QuantDemoire](../papers/2025-chen-quantdemoire.md): Sampling-based activation ranges and frequency-aware image restoration calibration; revised2026 abstract checked.


## Signed-extrema observers require state and service accounting

Refreshed **2026-12-07**. [OASIS/Orizuru](../papers/2026-wu-oasis.md) collects
current maxima and minima with shared-leaf tournament trees and retained masks.
Comparison count alone does not determine vector throughput or holding storage.
[LightNobel](../papers/2025-han-lightnobel.md) provides a bitonic hardware comparator.

- [AQuant CODEC](../papers/2026-song-aquant-codec.md): Exponent-similarity and delta-quantization hardware; screened abstract, full reconstruction/scheduling costs pending.

- [TM-IQR](../papers/2022-el-kurdi-zero-shot-dynamic-quantization.md): live clipping with sorted token maxima; hardware observation costs remain explicit.

- [Token-Group Quantization](../papers/2026-chung-token-group-quantization.md): prepared routing comparator.

- [WO2024224534A1](../papers/2024-ntt-clipping-aware-winograd.md): primary Figure 8 uses measured clipping to change subsequent scales or disable Winograd, with explicit later-frame feedback and prepared thresholds.

- [Fast Fourier Transform LogiCORE IP Product Guide PG109: Finite Word Length Considerations](../papers/2026-amd-fft-word-length.md): Existing hardware FFT automatic block scaling; range safety differs from adaptive width and neural quality.

Additional comparator: [desappan2021dynamicquantization](../papers/2021-desappan-dynamic-quantization.md) — Early range prediction and moving-average updates already target wide-buffer traffic; completed-current-group exactness is a different obligation.
- [`carli2010quantizedgossip`](../papers/2010-carli-quantized-gossip.md): Existing comparisons of probabilistic rounding, deterministic quantization and compensation in state averaging; preserve update location and input/graph assumptions.

- [`kim2026fixedgriddescent`](../papers/2026-kim-fixed-grid-stochastic-descent.md): Explicit fixed-grid contraction and hitting-time theory precedes scalar stochastic smoothers; live-input and resource-score claims need a separate valid construction.

- [`yao2022rapq`](../papers/2022-yao-rapq.md): Distinguish calibrated binary-scale optimization from runtime range control and clipping-free scale assumptions.

- [`agarwal2013mergeable`](../papers/2013-agarwal-mergeable-summaries.md): Summary mergeability needs a declared numerical query and acquisition contract.
