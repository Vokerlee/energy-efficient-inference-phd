# 08 — Accumulation precision and block-scale arithmetic

[Narrow-range product analysis](../papers/2025-mary-mikaitis-narrow-range.md): Separate scaling, input rounding, underflow and accumulation assumptions before transferring an error bound or proposing a live observer.

[Interval trailing-zero selection](../papers/2011-stackoverflow-interval-trailing-zero.md): Coarsest dyadic representative selection is established; finite-source numerical identities and hardware costs require separate proof.

[CUDA BF16 boundaries](../papers/2026-nvidia-bf16-constants.md): Maximum finite and infinity are distinct encodings; subnormal representation and matrix execution behavior require separate checks.

[Tritify](../papers/2026-karim-tritify-exact-integer-inference.md): Specified integer paths and range-based i64/i128 selection are existing controls; preserving their own bits differs from emulating a truncated floating instruction.

[A Practical Strategy of an Efficient and Sparse FWL Implementation of LTI Filters](../papers/2009-feng-sparse-finite-word-realization.md): Existing implicit implementation form already joins intermediate variables, finite-word effects, sparsity and scaling; new tensor conclusions require more than renamed notation.

[Numerical reproducibility for the parallel reduction on multi- and many-core architectures](../papers/2015-collange-parallel-reproducible-reduction.md): Expansion filtering and carry-save superaccumulation already provide adaptive exact retention; bandwidth-bound results do not imply free compute-bound work.

[Algorithms for Efficient Reproducible Floating Point Summation](../papers/2020-ahrens-reproducible-summation.md): Existing tunable binned state, independent conversion error and irreversible collector drops; reproducible is not universally exact.

[LiteRT INT8 specification](../papers/2026-google-litert-int8-specification.md): Signed activation and symmetric weight code ranges differ; scale and offset contracts remain explicit.

[Sinking Point](../papers/2019-zorn-sinking-point.md) tracks precision during
arithmetic; its uncertainty ranges are not sound error enclosures.

[Accumulation-aware voltage scaling](../papers/2026-maras-accumulation-aware-voltage.md)
combines prepared range constraints, masking and layer frequency settings.

[Robucci's arithmetic lecture](../papers/undated-robucci-iterative-arithmetic.md)
documents standard shift/subtract quotient selection; integer boundary
semantics and final circuit costs require explicit contracts.

Additional mathematical comparator: [Imai–Iri approximation](../papers/1986-imai-iri-polygonal-approximation.md) — Feasible-edge graph selection is classical; a numerical-envelope edge test and finite implementation need their own proof.

Additional mathematical comparator: [Concave tangent approximation](../papers/2012-magnanti-concave-piecewise-approximation.md) — Geometric support tables and multiplicative approximation are established; rounded metadata needs separate enclosures.

Additional comparator: [Simba / AUQ](../papers/2025-ben-basat-simba.md) — A short label plus shared randomness does not identify a narrow integer operand or its accumulation semantics.

Additional comparator: [ECASQ](../papers/2026-ben-basat-entropy-constrained-asq.md) — Symbol entropy and reconstruction alphabets do not identify the integer operand width or accumulation contract.

Additional comparator: [QUIVER](../papers/2024-ben-basat-quiver.md) — An optimized stochastic codebook does not by itself specify uniform integer operands, finite RNG probabilities or device accumulation.

Additional comparator: [Reproducible ExGEMM](../papers/2016-iakymchuk-reproducible-gemm.md) — Expansions, residual filtering and long accumulators precede generic adaptive exactness claims.

Additional comparator: [Integer GEMM error analysis](../papers/2026-abdelfattah-integer-gemm-analysis.md) — Exact integer slices and exact floating accumulation levels have separate width, alignment and carry conditions.

Additional comparator: [TR-ABFT](../papers/2026-hua-tr-abft.md) — Checksum representation and finite reduction domains.

Additional comparator: [Photonic Ozaki/ABFT](../papers/2026-hirasawa-photonic-ozaki-abft.md) — Integer checks and finite reconstruction require distinct contracts.

Additional comparator: [Online softmax](../papers/2018-milakov-online-softmax.md) — Running-reference rescaling has an explicit classical recurrence; finite arithmetic still matters.

Additional comparator: [Modulo operation unit](../papers/2022-liu-modulo-operation-unit.md) — Existing shift/compare/subtract hardware; recheck widths and rates for wide inverse results.

Additional comparator: [ren2026converttwice](../papers/2026-ren-persistent-ozaki-chains.md) — Persistent residue chains with prepared drop planning; base extension restores range, not lost precision.

Additional comparator: [li2026preservingupdates](../papers/2026-li-preserving-recurrent-updates.md) — Low-rank update bypass and directional rounding; refitting can shift old state values.

Additional comparator: [pan2026leapquant](../papers/2026-pan-leapquant.md) — Calibration-free boundary quantization, buffered updates and compensator tokens; charge window storage.

Additional comparator: [yao2026stepquant](../papers/2026-yao-stepquant.md) — Calibrated lifetime-aware bit map with live scale fitting; readout precedes writeback.

Live-overflow comparator: [shahar2025winogradoverflow](../papers/2025-shahar-dynamic-winograd-overflow.md) — Disclosed current overflow thresholds, shift counters and eight-bit Winograd; compensated scale is distinct from recovered low bits.

Additional comparator: [kadric2016accurate](../papers/2016-kadric-accurate-parallel-accumulation.md) — Correctly rounded exact sum; ordered intermediate rounding is a distinct target.

Additional comparator: [zhang2025fpannetworks](../papers/2025-zhang-accumulation-network-verification.md) — Conservative integer abstraction with exact bit-run counts; preserve the sum/TwoSum operation scope when extending to controller scores.

Additional comparator: [xie2026mmasimv3](../papers/2026-xie-mma-sim-v3.md) — GPU-accelerated exact simulation exists; instruction arithmetic contracts differ.

Additional comparator: [khodaiemehr2026zivsumcheck](../papers/2026-khodaiemehr-ziv-sumcheck.md) — Once-rounded reference; generic guards leave native-order certification open.

Additional comparator: [kapre2007optimistic](../papers/2007-kapre-optimistic-fp-accumulation.md) — Exact ordered sum via speculative prefixes and iterative correction.

Additional comparator: [bhatia2000variance](../papers/2000-bhatia-davis-variance.md) — Known range/mean variance bound; distinguish retained moments, population weights and conservative finite arithmetic.

Additional comparator: [yu2026mxattention](../papers/2026-yu-mxattention.md) — Data-free analytical scale optimum and quantized-mass consistency for video attention; the defined objective differs from every tensor's empirical optimum.

Additional comparator: [gupta2026scalesearch](../papers/2026-gupta-scale-search.md) — Current-block FP8 scale-code search minimizes reconstruction MSE; candidate costs and complete attention integration remain explicit.

Additional comparator: [chan1983variance](../papers/1983-chan-sample-variance.md) — Established pairwise/shifted variance algorithms; unweighted source results need a separate weighted finite contract.

Additional comparator: [higham2002accuracy](../papers/2002-higham-numerical-accuracy.md) — Rounding-model and arithmetic-contract foundation; reading covers publisher excerpts and the author lecture, not the full book.

Additional comparator: [tariq2016weightednoise](../papers/2016-tariq-weighted-noise-shaping.md) — Prepared receiver-weighted filter design; deterministic and statistical norms differ, with a critical PDF-sign erratum.

Additional comparator: [keung2026errorfeedback](../papers/2026-keung-error-feedback-design.md) — Metric-aware causal feedback and joint rotation; fixed-statistics optimum differs from finite-grid runtime guarantees.

Additional comparator: [xia2025sdqllm](../papers/2025-xia-sdq-llm.md) — Prepared oversampled weights require live activation expansion; recurrence and physical costs need separate checks.

Additional comparator: [korakitis2026fastqjl](../papers/2026-korakitis-fast-qjl.md) — Fast Gaussian-compatible sketches; dependent rows and dimension restrictions require separate hardware-size checks.

Additional comparator: [zandieh2025turboquant](../papers/2025-zandieh-turboquant.md) — Explicit QJL residual correction; unbiased inner products differ from MSE and paid fixed-array execution.

Additional comparator: [zandieh2024qjl](../papers/2024-zandieh-qjl.md) — Asymmetric Gaussian sign sketches; distinguish iid theory, practical orthogonalization and finite hardware formats.

Additional comparator: [gao2026vabft](../papers/2026-gao-v-abft.md) — Adaptive checksum thresholds with calibration and statistical assumptions; distinguish variance bounds from certificates.

Additional comparator: [Pedram et al. partial-sum encoding](../papers/2022-pedram-partial-sum-encoding.md) — Publisher-preview evidence for magnitude-based encoding and mixed-precision IPUs; discarded low bits must be distinguished from lossless integer-field bounds.

Additional mathematical comparator: [conway1982latticedecoding](../papers/1982-conway-sloane-lattice-decoding.md) — Known D_n parity correction and coset decoding; a transformed coefficient box needs separate bounded checks.

Additional technical disclosure: [gong2021winogradcalibration](../papers/2021-gong-winograd-calibration.md) — Calibrated transformed-domain scales and FP32 quantize/dequantize operations; distinguish live integer transforms and exact path compatibility.

Additional comparator: [knuth1995twoway](../papers/1995-knuth-two-way-rounding.md) — Known floor/ceil rounding preserving two ordered sets of partial sums; bounded filter rounding is a reuse of established mathematics.

Additional comparator: [feinberg2018scientific](../papers/2018-feinberg-memristive-scientific.md) — Crossbar complement recovery, precision scheduling and modeled ADC limits; no digital-bus energy transfer.

Additional comparator: [anonymous2026attentionsigmadelta](../papers/2026-anonymous-attention-sigma-delta.md) — Disclosure abstract: fixed-scale tile quantization and tile-shaped error feedback; proof unread.

Additional comparator: [zhang2025sageattention2](../papers/2025-zhang-sageattention2.md) — Runtime INT4/FP8 attention, instruction-layout quantization and separate FP32 accumulation.

Additional technical disclosures: [lossless hardware compression](../papers/2025-subramanian-lossless-hardware-compression.md) and [partial-sum compression](../papers/2024-li-partial-sum-compression.md). Treat these as technical prior art, not measured implementations.

Additional comparator: [ZFPe](../papers/2022-lim-zfpe.md) — FPGA activation compression and burst arbitration.

Additional comparator: [Efficient Quantization Training with Stochastic Rounding via Structured Subspace Randomness](../papers/2026-wang-s3r.md) — Training shares per-token thresholds and corrects realized mean error; RNG/VPU costs and induced covariance matter.

Additional comparator: [Stochastic Rounding in Low-Precision Transformer Inference: A Variable-Precision Emulation Study of a Small GPT-2](../papers/2026-chatelain-rounding-inference.md) — Site-dependent rounding in CPU arithmetic emulation; operand quantization, reduction order and final quality require separate controls.

Additional comparator: [The AetherFloat Family: Block-Scale-Free Quad-Radix Floating-Point Architectures for AI Accelerators](../papers/2026-morisaki-aetherfloat.md) — Preprint proposes custom formats and shared training RNG; deterministic inference and limited synthesis/QAT evidence require separate interpretation.

Additional comparator: [NITI: Training Integer Neural Networks Using Integer-only Arithmetic](../papers/2022-wang-niti.md) — Integer training uses dynamic shifts and input-bit pseudo-stochastic rounding; changing-input histograms do not prove conditional independence.

Additional comparator: [Sound Mixed Fixed-Point Quantization of Neural Networks](../papers/2023-lohar-sound-fixed-point.md) — Offline MILP and interval ranges produce error-bounded fixed-point networks; target arithmetic is part of the proof.

Additional comparator: [Stochastic rounding: implementation, error analysis and applications](../papers/2022-croci-stochastic-rounding.md) — Established stochastic rounding theory and implementations; finite random-bit precision and dependence remain explicit.

Additional comparator: [AWS Neuron: fused AdaLN, gated residual and FP8 quantization](../papers/2026-aws-adaln-quant.md) — Trainium fused gated residual/norm and live row FP8 packing; separate BF16 residual and explicit scale tail.

Additional comparator: [A tail inequality for quadratic forms of subgaussian random vectors](../papers/2012-hsu-quadratic-tail.md) — Known subgaussian quadratic-form tail bounds; explicit probability assumptions for randomized numerical controls.

Reviewed: **2026-11-08**. Four new focused sources, with shared microscaling,
vector-scaling, and energy evidence.

## Main finding

Operand quantization, exact integer partial sums, scale alignment, and final
accumulation are separate numerical stages.
[Block-FMA analysis](../papers/2020-blanchard-block-fma.md) motivates specifying
their actual semantics. [A2Q](../papers/2023-colbert-a2q.md) and
[A2Q+](../papers/2024-colbert-a2q-plus.md) establish constrained accumulation
methods, but rely on weight/training choices.

A narrow safe accumulator is therefore a candidate optimization, not an
automatic consequence of narrow inputs.

## Conservative integer bounds

For a block of K_b integer products with |a_i| <= A and |b_i| <= B:

```text
|sum_i a_i*b_i| <= K_b*A*B
```

A signed width w is sufficient if its positive limit covers that bound.
A tighter available bound is A*sum_i|b_i|, using known quantized weights.
These are elementary conservative deductions, not a new theorem or policy.

Include the actual signed ranges, bias, prior partial sum, asymmetric
zero-point corrections, and any fused residual. Bound intermediate values,
not just a final sum where cancellation happens to occur.

A block-local accumulator can be narrower than the complete reduction, but
this introduces another stage whose conversion/rescaling cost must be counted.

## Independently scaled K blocks

For one output element, a block-scaled multiplication has the form:

```text
c_hat = sum_b (sA_b * sB_b) * sum_i(qA_bi * qB_bi)
```

Scales may additionally depend on output row/column. Integer sums with different
scale products cannot simply be added as though they share one unit.

Choices include rescaling each partial result to floating point, aligning to
a shared integer domain, or retaining block exponents for later reduction.
Each changes rounding, storage, and hardware cost.
[VS-Quant](../papers/2021-dai-vs-quant.md) and
[MX](../papers/2023-rouhani-microscaling.md) provide representation baselines.

## Exactness claims need boundaries

FP32 can exactly represent integers within its consecutive-integer range, but
that fact alone does not make a scaled block reduction exact. Conversion,
non-power-of-two scales, overflow/underflow, and adding differently sized
partials can introduce error.

Likewise, a simulated FP32 sum does not reproduce a device's internal reduction
unless its ordering and rounding points match. Changing tile size or schedule
can change the numerical result even with the same operand formats.

The initial numerical reference must declare:

- product and accumulator formats;
- rounding/saturation/wraparound behavior;
- K-block length and partial-sum order;
- scale representation/application;
- bias, activation, and output-conversion placement.

## Hardware cost and possible adaptivity

[Microscaling reduction work](../papers/2025-cuyckens-mx-reduction.md)
demonstrates that reduction design deserves separate attention. Its component
results do not establish an array-wide percentage for our chip.

A future policy could use available activation bounds plus fixed weight
metadata to select an accumulator mode. It must know the bound before issuing
the affected work or retain a recovery path. Observed cancellation is not a
safe future bound.

Compare fixed wide accumulation, conservative bounded narrow accumulation,
and measured/predicted adaptive accumulation at equal operand quantization.
Then vary operand precision separately. This isolates benefits and errors.

## Required experiments

Use adversarial signed extremes, alternating signs, long reductions, abrupt
scale changes, and realistic activations. Compare overflow counts, numerical
error, and final task quality. Record alignment shifts, normalizations,
conversions, accumulator-buffer accesses, and fallback.

Quantization-aware retraining is a separate comparison category. Keep it out
of the primary fixed-weight activation experiment unless explicitly introduced.

## Additional accumulator and native-MX baselines

Supplement reviewed **2026-11-14**. The September report supplied discovery
leads; its numerical percentages and novelty verdicts are not imported.

| Source | Existing result | Transfer condition |
|---|---|---|
| [WrapNet](../papers/2021-ni-wrapnet.md) | Train for narrow wrap-around accumulation | Modified network/training, not exact unchanged inference |
| [Sakr et al.](../papers/2019-sakr-accumulation-width.md) | Model variance retention, chunking, and sparse reduction lengths | Statistical assumptions and training setting |
| [MXDOTP](../papers/2025-islamoglu-mxdotp.md) | Native scaled dot product with early accumulation | Wide internal representation and defined final rounding |
| [MX robotics hardware](../papers/2025-cuyckens-mx-robotics.md) | Precision-scalable arithmetic and component costs | Specified implementation and input activity |

A proposed runtime accumulator policy must distinguish three objectives:
exact bounded integer reduction, controlled floating-point information loss,
and task-tolerated approximation. A bound for one objective does not prove
another. Changing block length or skipping terms also changes reduction
semantics; a density-adjusted statistical estimate is not a worst-case bound.

Use the declared physical reduction order and scale alignment when testing
width changes. Compare conservative fixed width, a proven-bound mode where
applicable, and any approximate mode separately. Include promotion, state
transfer, and rounding costs, then evaluate full-model outputs.

Native MX support is an important baseline: comparison against repeated
software format conversion can exaggerate the headroom of a proposed
hardware policy. Component breakdowns motivate characterization; they do not
supply universal whole-array energy coefficients.

## Statistical rounding assumptions

Supplement reviewed **2026-11-15**. [Higham and Mary](../papers/2019-higham-mary-probabilistic-rounding.md)
make their rounding model explicit before deriving probabilistic bounds.
Distinguish such backward-error bounds from RMS identities for additive errors;
neither makes zero mean or independence automatic on an accelerator.

## Search and limits

Web searches on **2026-11-08** covered accumulator-aware quantization, A2Q+,
mixed-precision block FMA, and precision-scalable microscaling reduction.
Full-text focus: guarantees, arithmetic assumptions, and evaluation boundaries.

No dynamic accumulator algorithm or chip energy split has been established.
Safe widths, efficient variable-width hardware, and final-model quality all
require separate validation.

## Heterogeneous block rescaling comparator

Supplement reviewed **2026-11-22**. [ShatterQuant](../papers/2026-walczak-shatterquant.md)
includes block rescaling and output accumulation for mixed weight widths.
Compare its supported arithmetic and preparation; do not assume arbitrary
runtime activation formats inherit compatible partial-sum semantics.

## Coordinated rounding cost boundary

Supplement reviewed **2026-11-22**. [Product-aware rounding](../papers/2026-sao-product-aware-rounding.md)
is a comparator for receiving-product error with explicit finite-precision and
rounding-work caveats. Exact-arithmetic accuracy guarantees do not eliminate
controller work or prove a throughput/energy gain.

## Prepared precision, live monitoring and deferred accumulation

Supplement reviewed **2026-11-23**. These mechanisms require different baselines:

| Source | Mechanism already demonstrated or described | Reading boundary |
|---|---|---|
| [MIAO](../papers/2026-wong-miao.md) | Calibrated product/scale choices and stage-wise accumulator hardware in a weight-stationary MX array | Focused full text; cross-tile BF16 remains |
| [Overflow-driven DPS](../papers/2026-fasolino-overflow-dps.md) | Autonomous carry/sign-driven fixed-point MAC representation updates | Publisher abstract/introduction; complete algorithm pending |
| [FnRR boundaries](../papers/2026-he-bfp-accumulation-boundary.md) | Accumulation-width analysis and hierarchical chunking with hardware evaluation | Abstract/introduction/snippets; full assumptions pending |
| [Bucket Getter](../papers/2023-lo-bucket-getter.md) | Integer buckets preceding floating-point accumulation | Publisher abstract; assignment/flush/control details pending |
| [FAST](../papers/2021-zhang-fast.md) | Live BFP precision criterion with native multi-pass fMAC systolic execution | Focused full text; training setting |

Narrowing an accumulator, grouping exponents, and replacing repeated floating
accumulation with fixed-point work have direct prior art. Compare against an
optimized native block-scaled reduction, not only dequantization followed by
ordinary floating-point GEMM. Dynamic gating does not remove the hardware
area required by a fallback mode. Additional buckets also add registers and
merge work; fewer floating conversions alone do not establish net savings.

Static stage specialization in a weight-stationary array and live format
selection in an output-stationary array have different state and propagation
contracts. Describe the actual mapping before transferring a technique.
Missing full text is an unresolved comparison, not evidence of novelty.

## Microscaling direction through convolution lowering

Supplement reviewed **2026-11-23**. [MicroQonv](../papers/2026-facq-microqonv.md)
uses square source blocks and applies scales along the directions of its matrix
products. A source layout that avoids repeated quantization still requires
compatible scale boundaries in the consumer's reduction. Price scale application
and partial sums alongside saved conversion/storage actions.

## Adaptive buckets and floating finalization

Supplement reviewed **2026-11-23**. The reviewed
[Bucket Getter abstract](../papers/2023-lo-bucket-getter.md) explicitly includes
inter-bucket carries, adaptive circular buckets and a shared floating
accumulator. [US20250284460A1](../papers/2025-zhang-integer-fp-accumulation.md)
describes dynamic exponent caching and pending-overflow flushing before
floating finalization. [BFP-CIM](../papers/2024-chang-bfp-cim.md) also aligns
integer partial sums after live exponent grouping. Broad deferred conversion
or integer-inside/floating-outside claims therefore overlap prior hardware.
[Error Diffusion](../papers/2024-khodamoradi-error-diffusion.md) concerns a
different stage: preparing block-scaled models using inherited-error-aware
weight updates. A new controller needs a mechanism-level, matched-state/cost
comparison. Identify changes to the controller, arithmetic, state organization
or integration cost beyond these mechanisms.

## Input widening versus accumulator alignment

Supplement reviewed **2026-11-23**. [DeepSeek-V4](../papers/2026-deepseek-v4-scale-widening.md)
provides explicit prior art for absorbing fine FP4 scales into a wider FP8
operand representation. Input-lane representability and wide accumulator
capacity are separate constraints: a safe accumulated sum does not prove that
rescaled individual inputs fit a narrow lane. Conversely, exact operand
widening does not require an unchanged floating-point reduction order.

## Accurate GEMM versus finite-reference emulation

Supplement reviewed **2026-11-24**: [Brower et al.](../papers/2026-brower-emulation-guarantees.md)
use operand-derived exponent-span estimates to retain floating-point error
guarantees under fixed-point emulation. [Ozaki/Koizumi](../papers/2026-ozaki-fma-gemm.md)
analyze compensated FMA algorithms with explicit magnitude conditions.
[Ziv's test](../papers/2013-dinechin-ziv-test.md) is prior art for rounding-cell
acceptance. Accuracy relative to the real product and matching an explicitly
ordered finite-precision primitive must be kept separate. Runtime/metadata
costs and actual observation boundaries determine whether a hybrid is useful.

Supplement **2026-11-24**. [HAP](../papers/2026-luo-hap.md) explicitly accounts
for the dynamic zero-point vector/matrix correction and aggregation schedule.
The [ARCQuant abstract](../papers/2026-meng-arcquant.md) adds residual channels
inside GEMM. A single issued product can still contain additional reduction
work; compare expanded K, metadata, traffic and output accumulation, not only
the number of matrix-kernel launches.

## Block floating-point Winograd baseline

Screened **2026-11-30**. [Wong et al.](../papers/2021-wong-bfp-winograd.md)
report BFP Winograd hardware; the related institutional thesis abstract also
mentions integer encoding/channel accumulation. Shared-exponent transforms
are not a new direction by themselves. Full-text source-grid layout and scale
reconciliation remain unread; an abstract cannot rule out overlap with a
more specific feeder or quantized-storage proposal.

## Hierarchical input scales and compressed accumulation state

Supplement reviewed **2026-11-30**. [HBQ](../papers/2026-chen-hbq.md)
uses fine significand scales before coarse dequantization and requantizes
stored partial sums between high-precision updates. Compare both numerical
and memory boundaries: local result compression can increase resident tile
size and reduce reloads. Format names such as W4A5 do not imply integer
codebooks or direct compatibility with an INT8-only primitive.

## Live output-scale prediction and its buffering baseline

Supplement reviewed **2026-11-30**. [PsumQuant](../papers/2026-hwang-psumquant.md)
predicts partial-sum scales from current activations using calibrated projection
vectors. It explicitly compares prediction against max-reduction delay buffers.
Distinguish output encoding from wider accumulated state, and price predictor
work, raw retention, alignment and packing before claiming traffic savings.

## Grouped compressed accumulation

Supplement reviewed **2026-11-30**. [APSQ](../papers/2025-tan-apsq.md)
combines QAT-prepared power-of-two scales, recurrent accumulation and grouped
partial-sum storage. Group size changes repeated rounding and state organization;
compare matched dataflow, buffer capacity and quality. Its control schedule is
separate from live range estimation.

## Guarded narrow internal accumulation

Supplement reviewed **2026-11-30**. [MGS](../papers/2026-natesh-mgs.md)
uses narrow accumulators with overflow-triggered wide transfers and a separate
exponent-binned floating-point path. This concerns internal reduction hardware;
it does not itself compress output-buffer accesses. Preserve its product and
normalization semantics when choosing a numerical reference.

## Stored rounding information and future precision changes

Reviewed **2026-12-01**. [Kornerup et al., Sections 2–3](../papers/2012-kornerup-rn-representation.md)
already encode rounding information with an appended bit. Its RN tie rule is
not IEEE ties-to-even. For a compressed intermediate or source representation,
specify which later roundings remain valid and compare matched semantics;
neither an extra bit nor truncation-based rounding alone establishes novelty.


## Exact residue-domain integer filtering

[Liu and Mattina 2020](../papers/2020-liu-residue-winograd.md) is a strong baseline for large-tile integer Winograd without transform clipping. Multiple residue products and a sufficient signed reconstruction range are required; include modular conversion, additional weight planes, buffering and reconstruction rather than counting only the smaller transform grid.

## Structured transforms and format contracts

Reviewed **2026-12-01**. [Online Temporal Rotations for 2 Bit KV-Cache Quantization in Video Diffusion Transformers](../papers/2026-lucas-temporal-rotations.md): TRQ avoids a dense transform; forward/inverse costs still matter.

Reviewed **2026-12-01**. [Chiplet aware adaptable quantization](../papers/2024-sheikh-chiplet-adaptable-quantization.md): Producer-side previous-statistic quantization is existing hardware disclosure. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-01**. [Sketching the Error, Not the Product: Post Hoc Fault Recovery for Half Precision GPU Matrix Multiplication](../papers/2026-napolean-fp-sketch.md): projected numerical observers require explicit noise assumptions and complete runtime cost accounting.

Reviewed **2026-12-01**. [On the Robustness of Sparse Randomized Sketching to FP16 Rounding on GPUs](../papers/2026-jeendgar-sparse-sketch-rounding.md): projected numerical observers require explicit noise assumptions and complete runtime cost accounting.

Reviewed **2026-12-01**. [Asymmetric quantization of multiple-and-accumulate operations in deep learning processing](../papers/2019-lin-asymmetric-mac.md): Hardware asymmetric MAC and explicit Winograd offset correction precede a new range selector. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-02**. [elarar2025mixedaccumulation](../papers/2025-el-arar-mixed-accumulation.md): Low-precision first pass, output-based sensitivity estimates and selective higher-precision recomputation already exist.

Reviewed **2026-12-02**. [lam2020precisionbatching](../papers/2020-lam-precision-batching.md): Runtime-selectable bit-plane execution with offline precision search; no autonomous current-block error controller.


## Calibrated scaling and live approximate-MAC modes — 2026-12-02

[AEMAC](../papers/2026-liu-aemac.md) combines online magnitude dispatch and fixed bias injection with offline-prepared scales/thresholds. Distinguish current-mode selection from autonomous range adaptation; the uniform-error mixture is conditional, not a general output-quality guarantee.


## Current FP8 comparison baseline — 2026-12-03

[NVIDIA current/blockwise/MXFP8 recipes](../papers/2026-nvidia-current-block-fp8.md)
provide live maximum-based FP8 encoding with tensor,128-value and32-value
scales. Compare these established formats before attributing eight-bit traffic
reduction to a new integer selector. Scale grouping, physical dot-product width,
metadata and partial-rescaling costs must be distinguished. The canonical review
records reading scope and architecture-specific limitations.


## Approximate normalization providers — 2026-12-03

[Kang and Wang (2026)](../papers/2026-kang-softmax-rmsnorm.md): see the canonical review.

## Randomness quantity and rounding contracts

[Fitzgibbon and Felix](../papers/2025-fitzgibbon-few-bit-stochastic-rounding.md) and
[Lumbroso](../papers/2013-lumbroso-random-bit-sampling.md): see the canonical reviews.

- [Performing Arithmetic Operations on Round-to-Nearest Representations](../papers/2011-kornerup-rn-arithmetic.md): see the canonical review and its comparison limits (reviewed2026-12-04).

- [A Block Minifloat Representation for Training Deep Neural Networks](../papers/2021-fox-block-minifloat.md): see the canonical review and its comparison limits (reviewed2026-12-04).


## Storage versus computation types — 2026-12-04

[Zac](../papers/2019-xiao-zac.md): see the canonical review for established representation-conversion optimization and its runtime-control comparison boundary.


## Nested integer representations — 2026-12-04

[NestQuant](../papers/2025-xie-nestquant.md): see the canonical review for weight nesting, residual-bit precedent and the activation-control comparison boundary.

- [`sanchezflores2024systolicenergy`](../papers/2024-sanchez-flores-systolic-energy.md): FP16/INT16 FPGA comparison with CPU quantization, selectable partial-sum narrowing and explicit PMBus measurement. Arithmetic type, storage width and current-range control are distinct.

- Refreshed 2026-12-04: [NVDLA CMAC/CACC](../papers/2026-nvidia-nvdla-winograd.md) places Winograd inverse post-additions before buffered accumulation. Assembly-SRAM feedback, prefetch and backpressure are strong output-lifetime baselines; not every coordinate requires a separate spill.

[urban2026approximatehaar](../papers/2026-urban-approximate-haar.md): Approximate-add/subtract Haar hardware; public abstract/intro scope, no transferred quality or energy numbers. Access and transfer limits are in the canonical review.

[inayat2021cpafactored](../papers/2021-inayat-cpa-gemmini.md): Factored carry/rounding logic trades PE arithmetic against doubled carry-save state and migration registers. Scope/assumptions are in the canonical review.

[wang2026mfsa](../papers/2026-wang-mfsa.md): Shared multi-format dot-product PEs and live block-scale rebasing; separate arithmetic support from autonomous statistics/policy. Scope/assumptions are in the canonical review.

[FlashNorm: Fast Normalization for Transformers](../papers/2024-graef-flashnorm.md): Known norm-weight folding, deferred row scaling and bias/centering handling; distinguish finite-precision and graph eligibility. Reading scope and limits are in the canonical review (2026-12-04).

[M2XFP: A Metadata-Augmented Microscaling Data Format for Efficient Low-bit Quantization](../papers/2026-hu-m2xfp.md): Online activation refinement, packed metadata and explicit systolic decoder/PE/encoder support. Reading scope and transfer limits are in the canonical review (2026-12-05).

[When Double Rounding is Correct](../papers/2026-saiki-correct-double-rounding.md): Mechanized rerounding conditions and format inference; distinguish query carriers from general simulation. Reading scope and transfer limits are in the canonical review (2026-12-05).

- [OCP Microscaling Formats (MX) Specification, Version 1.0](../papers/2023-ocp-microscaling-specification.md): MX numeric semantics leave physical scale placement and detailed scale-selection algorithms open; separate scale planes are a required comparator.

- [CUTLASS block-scaled scale layout](../papers/2026-nvidia-cutlass-scale-layout.md): Existing quantizer-produced swizzled scale storage with explicit padding; distinguish producer obligations from API tags and target banking.

- [Adaptive Ozaki](../papers/2026-carson-ma-adaptive-ozaki.md): established bound-driven splitting; see comparison limits.

- [Ozaki posterior validation](../papers/2016-ozaki-posteriori-validation.md): abstract-level numerical exactness prior.

- [PhotoFourier](../papers/2023-li-photofourier.md): established pre-ADC accumulation; model-specific conversion costs.

- [Optical Winograd disclosure](../papers/2023-mehrabian-optical-winograd-disclosure.md): inverse before ADC already described.

- [rojkov2026gainranging](../papers/2026-rojkov-gain-ranging-mac.md): Live exponent normalization and modeled conversion costs.

- [hong2025adaptiveadc](../papers/2025-hong-adaptive-adc.md): Software Lloyd–Max preparation, programmed thresholds and paired-ADC boundary refinement; no current-block update loop demonstrated.


## Unequal operand widths and approximate merging — 2026-12-06

[Guo et al.](../papers/2021-guo-asymmetric-signed-multiplier.md) describe signed
unequal-width decomposition and reconfiguration. Their approximate merger is
an additional arithmetic change, so its FPGA result cannot substitute for an
exact native-odd-bit comparator or determine live activation-selection quality.


- [Integer-exact microscaling](../papers/2026-kang-integer-exact-microscaling.md): prepared-weight scale folding; distinguish live-activation control and simulated bypass.

- [Boldo and Melquiond](../papers/2008-boldo-rounding-to-odd.md): round-to-odd and the AddOddEven late-addition lemma are direct priors; check their range and relative-size premises.

- [Diff4Diff](../papers/2026-bich-diff4diff.md): fixed, unfitted CFG mean/difference coordinates already exist; paired-source availability and hardware costs remain explicit.

- [GCBT](../papers/2026-jiang-gcbt.md): calibrated guidance-aware branch rotations are prior art; current-block adaptation and its cost need separate evidence.

- [GAMP](../papers/2026-shafi-gamp.md): offline guided-output activation allocation; distinguish gap-only, branch-wise and final guided metrics, and test actual fixed-width controls.

Additional comparator: [zou2026mixfp4](../papers/2026-zou-mixfp4.md).

Additional comparator: [jang2025blockdialect](../papers/2025-jang-blockdialect.md).

Additional comparator: [chen2025oalama](../papers/2025-chen-oa-lama.md).

- [`habi2020hmq`](../papers/2020-habi-hmq.md): Learned power-of-two thresholds and memory-constrained activation bit widths; distinguish live range selection.

- [`vanbaalen2020bayesianbits`](../papers/2020-van-baalen-bayesian-bits.md): Learned residual precision gates and zero-bit pruning; distinguish power-of-two bit widths from binary scales.

- [`rouhani2023microexponents`](../papers/2023-rouhani-shared-microexponents.md): Hardware-selected two-level exponents and modified dot reductions; calibration-free casting already exists.

- [`amd2026twolevel`](../papers/2026-amd-quark-two-level.md): Documented live block/pair exponent selection and explicit metadata; software emulation is not native integer-array support.

- [`nvidia2026ptxreciprocal`](../papers/2026-nvidia-ptx-reciprocal.md): Explicit reciprocal rounding/FTZ contracts; virtual ISA operations do not establish native latency or energy.

- [`oh2026qflash`](../papers/2026-oh-qflash.md): Live scales and fused integer accumulation; granularity costs.

- [FPGA QFlash](../papers/2026-lou-qflash-fpga.md): prepared quantization and live softmax state in fused HLS engines; distinct from the GPU QFlash current-scale implementation.

- [SignRot](../papers/2026-gim-signrot.md): Prepared sign alignment plus asymmetric activation quantization; single-pass calibration and online sign-flip boundary.

- [VisionMX](../papers/2026-cohen-visionmx.md): Primary AAC calibration objective reviewed; prepared channel correction is distinct from dynamic block scales.

- [DVD-Quant](../papers/2026-li-dvd-quant.md): Primary activation-scaling and bit-switching rules reviewed; implementation and hardware cost remain unverified.

- [`urbinati2024sumtogether`](../papers/2024-urbinati-sum-together-design.md): Prepared precision and affine-correction hardware.

- [`xie2025amove`](../papers/2025-xie-amove.md): Online cluster scales; coupled dequantization.


## Distinguish final narrowing from feedback-state compression

Refreshed **2026-12-07**. [Hattink et al.](../papers/2020-hattink-winograd-memories.md)
accumulate spatial contributions in32-bit fixed point and narrow memory output
to16 bits. This is not evidence that every recurrent partial update is stored
at16 bits; precision claims must identify the exact stage and rounding order.

- [Mannocci et al.](../papers/2026-mannocci-aimc-precision.md): Shifted slice errors must be included alongside quantization and stored-state rounding.

- [ALOHA-FP2I](../papers/2024-rathor-aloha-fp2i.md): Hardware rounding comparator; indexed excerpts only, without target-cycle or divider equivalence.

- [ATRQ](../papers/2025-cai-atrq.md): Embedded mixed-range records, split outlier PE and accumulator comparator; screened abstract, exact policy/format pending.

- [MoBiQuant](../papers/2026-wang-mobiquant.md): Learned runtime weight-slice routing; distinguish activation control, preparation and conditional residue guarantees.

- [AQuant](../papers/2023-li-aquant.md): calibrated rounding borders evaluated on current activations; fused preparation remains a strong comparator.

- Refreshed2026-12-07: [Fasolino DPS](../papers/2026-fasolino-overflow-dps.md), focused per-MAC truncating control and slower block-exponent hysteresis; hierarchical hardware adaptation is existing prior.

- Exact-fast-product comparator: [xie2026prefixfmm](../papers/2026-xie-prefix-invariant-fmm.md) — Bounded integer intermediates, calls confined to scale groups and prescribed rescaling order certify a reference operator; algebraic rank and fixed-array issue count remain distinct.

- Complex-layout comparator: [caday2026twom](../papers/2026-caday-modular-two-m.md) — The 2M Multiplication Algorithm for Complex Matrices; see canonical review for accessed sections and comparison limits.

- Retention/order comparison refreshed2026-12-08: [zhang2025integerfpaccum](../papers/2025-zhang-integer-fp-accumulation.md), Figures30–32, explicitly includes resident accumulation and cache-access reductions. Its deferred final rounding must not be equated to an arbitrary original FP32 addition order.
Additional comparator: [TorchLean rounding contracts](../papers/2026-torchlean-attention-rounding.md) — Online-rescaling premises and observed addition-absorption bridges; static guards and native correspondence need separate proofs.

- [Stochastic Rounding Variance and Probabilistic Bounds: A New Approach](../papers/2023-el-arar-variance-sr.md): Variance-based SR bounds; operation-rounding and activation-rounding contracts differ.

- [Probabilistic error analysis of limited-precision stochastic rounding](../papers/2025-el-arar-limited-sr.md): Finite random bits introduce bias; probability guarantees retain implementation assumptions.

Additional comparator: [LAMP: Look-Ahead Mixed-Precision Inference of Large Language Models](../papers/2026-budzinskiy-lamp.md) — Preserve the reviewed numerical, observation and implementation scope.

Additional comparator: [How to grade the accuracy of the BLAS](../papers/2026-demmel-grading-blas.md) — Preserve the reviewed numerical, observation and implementation scope.

Additional comparator: [LampAttention](../papers/2026-budzinskiy-lampattention.md) — Block-aware adaptive refinement and dedicated hardware are already studied.

Additional comparator: [Arithmetic-information disclosure](../papers/1997-daumas-sticky-accumulation.md) — Distinguish available numerical metadata from a validated policy and complete hardware cost.

Additional comparator: [Arithmetic-information disclosure](../papers/2018-jorgensen-error-bound-format.md) — Distinguish available numerical metadata from a validated policy and complete hardware cost.

Additional comparator: [Arithmetic-information disclosure](../papers/2026-cn121523639-error-budget.md) — Distinguish available numerical metadata from a validated policy and complete hardware cost.

Additional comparator: [Arithmetic-information disclosure](../papers/2022-yang-multi-input-sticky-adder.md) — Distinguish available numerical metadata from a validated policy and complete hardware cost.

Additional comparator: [nathan2013rebits](../papers/2013-nathan-recycled-error-bits.md) — Architecturally recycled addition errors already support correction; compare complete state and dataflow costs.

Additional comparator: [pardo2018numericerror](../papers/2018-pardo-numeric-accumulation-error.md) — Programmable lost-mantissa notifications are existing ISA material, distinct from accumulated-error certificates.

Additional comparator: [park2026odddot](../papers/2026-park-odddot.md) — Correct round-to-odd dot products can support narrower rounding; ordinary per-operation sticky sums do not suffice.

Additional comparator: [llvm2026scaledcontract](../papers/2026-llvm-scaled-contract.md) — Existing scale-map-aware contraction semantics; algebraic decomposition does not fix a bitwise arithmetic contract.

Additional comparator: [abdurakhmanov2026mxcholesky](../papers/2026-abdurakhmanov-error-controlled-mx-cholesky.md) — Error-controlled precision ladder includes underflow; the local representation theorem does not bound the final factorization error.

Additional comparator: [chakraborty2006blocklms](../papers/2006-chakraborty-block-lms.md) — Rescaling retained data during exponent transitions is established; exact original-source rerounding requires a separate contract.

Additional comparator: [nascimento2023hyperblock](../papers/2023-nascimento-hyperblock.md) — The primary author abstract proposes grouping exponents to reuse quantized tensors; full-text rounding and update contracts remain unchecked.

Additional comparator: [rump2012errorestimation](../papers/2012-rump-error-estimation-sum-dot.md) — Gradual-underflow product error and summation-order premises are established numerical foundations; a finite-reference matrix observer must preserve those assumptions and charge its own computation.

- [`blelloch1993prefix`](../papers/1993-blelloch-prefix-sums.md): Associative scan and recurrence lifting are established; native rounding, summary closure and operator costs need explicit proofs.

- [`mikaitis2026stagnation`](../papers/2026-mikaitis-stagnation-detection.md): Existing dynamic absorption/stagnation diagnostics; distinguish one-trajectory counters from context-independent continuation summaries.

- [`benbasat2018approximatequery`](../papers/2018-ben-basat-approximate-query-processing.md): Existing approximate-rank state bounds; a native continuation reduction must preserve query and error conventions.

- [`papadantonakis2009saturated`](../papers/2009-papadantonakis-saturated-accumulation.md): Existing compact saturated-accumulator transition and parallel composition; non-associativity alone is not a storage or sequential-work obstruction.

- [`denton2014affine`](../papers/2014-denton-affine-catalan.md): Order-preserving skew-periodic integer maps have an existing algebraic abstraction; regressiveness is an additional condition, and numerical validity and costs require separate analysis.

- [`dumas2011kronecker`](../papers/2011-dumas-kronecker-packing.md): Exact floating-point packing has established size constraints; source-code acquisition must prove coefficient range, partial-sum exactness and decoding cost separately.

- [`llnl2026zfperrorcontracts`](../papers/2026-llnl-zfp-error-contracts.md): Representation and transform error require distinct contracts.

- [`hattangady2011bfpinterval`](../papers/2011-hattangady-bfp-interval-alu.md): Existing common-exponent interval arithmetic and conditional overflow scaling; distinguish enclosure correctness from exact encoding-error queries.

- [`diffenderfer2019zfperror`](../papers/2019-diffenderfer-zfp-error-analysis.md): Existing bit-level shared-exponent conversion and compositional codec bounds; rounding and transform premises remain explicit.

- [`stevens2021softermax`](../papers/2021-stevens-softermax.md): Integer ceiling maxima and shift-based dyadic renormalization already exist; intermediate widths and final division remain part of the numerical contract.

- [`dong2026hifa4`](../papers/2026-dong-hifa4.md): Matched quantized numerator and denominator are established; projected latency is distinguished from measurement.

- [`ni2026nvfp4mla`](../papers/2026-ni-nvfp4-mla.md): Shared two-dimensional blocks and factored score scales avoid existing requantization boundaries.

- [`borgnat2002dsi`](../papers/2002-borgnat-discrete-scale-invariance.md): Discrete versus continuous scale invariance is an existing mathematical distinction.

- [`lau2026pcast`](../papers/2026-lau-pcast-precision.md): Iteration order, scale criteria and underflow guarantees depend on explicit assumptions.

- [`lim2022rlibmall`](../papers/2022-lim-rlibm-all.md): Match the intermediate exponent and rounding premises explicitly.

- [`riscv2026imescales`](../papers/2026-riscv-integrated-matrix-scale-semantics.md): Internal exponent scaling differs from rounded scale products.

- [`vinayakumar2026scaleplacement`](../papers/2026-vinayakumar-scale-placement.md): Scale-placement equivalence depends on arithmetic and reduction structure.

- [`hwang2025floatingexpressivity`](../papers/2025-hwang-floating-point-expressivity.md): Sequential rounding already amplifies and distinguishes inputs; operation and query restrictions govern transfer.

- [`park2026executionexpressivity`](../papers/2026-park-floating-point-execution-expressivity.md): Reduction order is explicit in the existing representability apparatus; a fixed-model error guarantee is a different claim.

- [`hwang2025floatinterval`](../papers/2025-hwang-floating-point-interval-completeness.md): Floating-point affine primitives already have interval-completeness theory; distinguish existence from restricted native cost.

- [`burris1981universalalgebra`](../papers/1981-burris-universal-algebra.md): Compatible ordered quotients for min/max have a classical algebraic foundation; a numerical representation still needs its own contract.

- [`neal2015superaccumulators`](../papers/2015-neal-exact-superaccumulators.md): Exact retained accumulation is established; distinguish rounded products, serialized state and working accumulator cost.

## Scaling before a nonlinear normalization

[I-BERT](../papers/2021-kim-ibert.md) provides the integer
square-root LayerNorm control. [FQ-ViT](../papers/2022-lin-fq-vit.md)
prepares dyadic channel factors and aligns codes before its
moment reduction. A grouped-moment route based on live exponents
must compare its retained state, rounding order and publication
against that existing shift-and-reduce control.

## Which redundancy can pay for a scale?

[RaZeR](../papers/2026-chen-razer-zero-remapping.md) spends the
redundant zero on another numerical value.
[MX+](../papers/2025-lee-mx-plus.md) spends outlier exponent bits on
precision. [Heilper and Singer](../papers/2025-heilper-lossless-low-precision.md)
report an unsuccessful FP4 byte-packing test. Compare the exact
numeric contract first, then the code. A variable scale stream can
use a [Rice-style representation](../papers/2020-ccsds-lossless.md)
but needs a storage and restart test.
