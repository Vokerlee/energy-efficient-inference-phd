# 04 — Hardware-driven dynamic activation quantization

[Vector sums](../papers/1993-brickell-saks-vector-sums.md),
[tiling vertices](../papers/2017-galashin-postnikov-purity.md) and
[lattice points](../papers/2011-dadderio-moci-zonotope.md) give three
controls for counting outputs after scaling. Compare the discrete code
image, the continuous image and the set of answers allowed by a tolerance.

[Biased rounding](../papers/2020-xia-improved-stochastic-rounding.md): A scalar probability tradeoff is prior; a receiving-error certificate and finite native costs need separate justification. [De-biasing Diffusion](../papers/2025-anonymous-debiasing-diffusion.md) is a directly relevant abstract-only prior lead.

[Lancaster copulas](../papers/2026-koudou-lancaster-copulas.md): Dependence expansions are prior; finite-format error moments require their own attainable source-law argument.

[One-sided QMC bounds](../papers/2024-gnewuch-nonnegative-discrepancy.md): Quantify a coupling defect before paying to enforce independence.

[Hammersley nets](../papers/2006-kritzer-hammersley-nets.md): Prefix coverage is prior; the finite converter must justify which prefixes control rounding.

[Quack packed rounding](../papers/2026-quack-packed-stochastic-rounding.md): Shared/reversed random bits require input-dependent joint-law analysis.

[PTX stochastic conversion](../papers/2025-nvidia-ptx-stochastic-conversion.md): A stochastic instruction still needs a caller-side random-law contract.

[Strong multiply-add-shift](../papers/2015-thorup-high-speed-hashing.md): Guard-bit and high-bit rules are prior; preserve their seed and input premises.

[Orthogonal arrays](../papers/2002-rains-orthogonal-arrays.md): Finite pairwise-uniform threshold contracts have established combinatorial machinery.

[Pairwise dither](../papers/2026-lin-pairwise-dither.md): Separate continuous random laws from finite threshold generation.

[Hierarchical lattice LUTs](../papers/2025-kaplan-hierarchical-lattice-lut.md): Boundary ownership, overload-driven scaling and lookup access costs are established considerations.

[Matryoshka quantization](../papers/2025-nair-matryoshka-quantization.md): Weight-oriented nested-code prior; its slicing semantics differ from independent current-source activation quantization.

[Conservative covariance quantization](../papers/2021-funk-conservative-covariance.md): Diagonal dominance is established; its quantified object and guarantee matter.

[Contraction-gauge preconditioning](../papers/2026-sao-contraction-gauge.md): Preserve stochastic, deterministic and native-execution distinctions when transferring the unified model.

[Metric-driven mixed precision](../papers/2024-rasquinha-metric-mixed-precision.md): Format guidance, dynamic scales and tensor statistics are prior; exact runtime source predicates and their physical acquisition require separate evidence.

[Scalable-codebook parameter calculation](../papers/2026-idelbayev-compression-parameters.md)
explicitly gives fixed-assignment least-squares scale fitting for neural data.

[Least-squares binary quantization](../papers/2020-pouransari-least-squares-binary.md)
already fits scales from observed values; its inference uses stored scalars.

[Berend–Kontorovich](../papers/2013-berend-kontorovich-kearns-saul.md) supplies
a probability-dependent Bernoulli exponential bound; finite stochastic
rounding still needs its implemented bias and joint-randomness contract.

[Adaptive sigma-delta](../papers/2001-aldajani-adaptive-sigma-delta.md) is
prior art for feedback-aware range adaptation, distinct from neural quality.

[SnaPEA](../papers/2018-akhlaghi-snapea.md) already uses partial sums for
early ReLU decisions; remaining-product precision needs its own error contract.

[PDE-based quantization](../papers/2022-ben-yair-pde-quantization.md) changes
smoothing/architecture; compare a frozen-graph observer separately.

[AFIQ](../papers/2026-anonymous-afiq.md) reports calibrated channel selection;
its pinned artifact recomputes live cohort masks. Quality evaluation and timed
mixed GEMMs are separate paths, so compare observation and integration costs.

[MatMoE](../papers/2026-wei-matmoe.md) selects weight precision from live
routing scores; compare activation decisions and native arithmetic separately.

Additional comparator: [Neural dimensional analysis](../papers/2026-kim-neural-dimensional-analysis.md) — Shared-scale and per-token quantization have different directional-error contracts.

Additional comparator: [Simba / AUQ](../papers/2025-ben-basat-simba.md) — Shared-randomness adaptive codebooks are prior art; preserve the actual rounding and reconstruction law.

Additional comparator: [ECASQ](../papers/2026-ben-basat-entropy-constrained-asq.md) — Adaptive levels from arbitrary permitted alphabets are existing work; physical online mode constraints require separate comparison.

Additional comparator: [QUIVER](../papers/2024-ben-basat-quiver.md) — Current-vector level optimization already has exact/approximate and weighted implementations; array-compatible coding and paid selection remain separate.

Additional comparator: [PD-Quant](../papers/2023-liu-pd-quant.md) — Prepared activation-scale search differs from current-input hardware decisions.

Additional comparator: [Matrix equilibration](../papers/1969-van-der-sluis-equilibration.md) — Weighted norm analysis is classical; changing certificate coordinates does not require changing deployed operands.

Additional comparator: [SmoothQuant shared-input source](../papers/2024-smoothquant-shared-input-source.md) — Common smoothing across several consumers is existing prepared behavior, not a new live quantization policy.

Additional comparator: [Model Optimizer source](../papers/2026-nvidia-shared-input-quantization-source.md) — Common prescale and quantizer-metadata preparation already exist; current-group hardware adaptation is a separate question.

Additional comparator: [DualQuant](../papers/2026-salmani-dualquant.md) — Calibration-free prepared rescaling still uses live format-native quantization.

Additional comparator: [Nonsubtractive dither](../papers/2000-wannamaker-nonsubtractive-dither.md) — Constant input-independent moments are established; finite digital semantics need their own contract.

Additional comparator: [Finite attention responses](../papers/2026-huang-finite-attention-responses.md) — Exact sparse repair already exists; reference-free observation and cost require separate treatment.

Additional comparator: [HAC](../papers/2026-ichikawa-headwise-attention-correction.md) — Covariance-driven diagonal correction is established beyond quantization.

Additional comparator: [Complementary Lattice Correction](../papers/2026-nguyen-complementary-lattice-correction.md) — Non-increasing quantization MSE under a verified correction budget is established; current-residual activation decisions need their own construction and cost comparison.

Additional comparator: [Sum-product error graphs](../papers/2025-castro-sum-product-rounding.md) — Shared noisy ancestors in multiplicative paths affect the rounding law; conditional centering and drift need explicit treatment.

Additional comparator: [Probabilistic neural rounding analysis](../papers/2026-beuzeville-neural-rounding.md) — Conditional arithmetic-noise and activation assumptions precede a probabilistic guarantee; finite-bit controller semantics require separate proof.

Additional comparator: [Optimal moment inequalities](../papers/2005-bertsimas-optimal-moment-inequalities.md) — Moment-compatible worst-case risk and polynomial certificates are established; a cheap finite-law activation controller requires separate construction.

Additional comparator: [Correlated Quantization](../papers/2022-suresh-correlated-quantization.md) — Shared dependence is established prior; distinguish mean estimation from signed inference combinations.

Additional comparator: [CoSR](../papers/2026-cai-cosr.md) — Current operator-aware rounding couplings preserve marginals; RNG, statistics and activation-reuse costs remain separate.

Additional comparator: [GateRQ](../papers/2026-chen-gaterq.md) — Current gates select code depth after an initial low-bit read; dense projection execution is a different cost contract.

Additional comparator: [Quamba2](../papers/2025-chiang-quamba2.md) — Static scales and evolutionary block assignments differ from current-control precision decisions.

Additional comparator: [Quamba](../papers/2024-chiang-quamba.md) — Prepared SSM recipe and scaling ablations; distinguish coefficient assumptions from a live precision policy.

Additional comparator: [FIFO precision control](../papers/2026-papadopoulou-fifo-precision.md) — Congestion-driven modes differ from activation-range selection.

Additional comparator: [kashikar2023exponentsharing](../papers/2023-kashikar-exponent-sharing.md) — Older lossless weight exponent-sharing comparator; abstract only, exact encoding and hardware details unavailable.

Additional comparator: [fan2026zipserv](../papers/2026-fan-zipserv.md) — Prepared exponent windows, BF16 escapes and fused Tensor Core register decoding; compare actual activation preparation and layout.

Additional comparator: [zhang2025dfloat11](../papers/2025-zhang-dfloat11.md) — Prepared Huffman exponent coding with exact BF16 reconstruction; metadata and materialization are explicit costs.

Additional comparator: [yao2026stepquant](../papers/2026-yao-stepquant.md) — Calibrated lifetime-aware bit map with live scale fitting; readout precedes writeback.

Live-overflow comparator: [shahar2025winogradoverflow](../papers/2025-shahar-dynamic-winograd-overflow.md) — Disclosed current overflow thresholds, shift counters and eight-bit Winograd; compensated scale is distinct from recovered low bits.

Additional comparator: [zhou2026stepbystep](../papers/2026-zhou-step-by-step-bitwidth-search.md) — Timestep/layer bitwidth search; live-information contract remains unreviewed.

Additional comparator: [machgen2026openvc](../papers/2026-machgen-open-vc-attention.md) — Pinned ExpCast implementation, traversal and paid value repair; private captures and source-specific Q/K sensitivity diagnostics.

Additional comparator: [huang2026comixkv](../papers/2026-huang-comixkv.md) — Online range-based sensitivity and byte-budgeted cache widths; observed-window bound is distinct from future-block planning.

Additional comparator: [yu2026mxattention](../papers/2026-yu-mxattention.md) — Data-free analytical scale optimum and quantized-mass consistency for video attention; the defined objective differs from every tensor's empirical optimum.

Additional comparator: [du2026bitdecoding](../papers/2026-du-bitdecoding-fp4.md) — Prepared key/threshold parameters combine with live probability and key-scale decisions; dual query products and native FP4 costs remain explicit.

Additional comparator: [gupta2026scalesearch](../papers/2026-gupta-scale-search.md) — Current-block FP8 scale-code search minimizes reconstruction MSE; candidate costs and complete attention integration remain explicit.

Additional comparator: [wei2026compressionrisk](../papers/2026-wei-runtime-compression-risk.md) — Anytime cumulative-loss admission for KV writes; local served-TV laws and unresolved network propagation have distinct scopes.

Additional comparator: [song2026zenattention](../papers/2026-song-zenattention.md) — Write-once FP4 records, live bias statistics and age-based eight-bit tiers for compute-heavy streaming video attention.

Additional comparator: [he2026decoattention](../papers/2026-he-deco-attention.md) — Runtime principal-residual correction is appended to the same MMA; sampled Gram matrices, projections and eigensolver are paid preparation.

Additional comparator: [li2026vcattention](../papers/2026-li-vc-attention.md) — Online value grouping, block-mean restoration and quantized-mass normalization; permutation legality and preprocessing remain costs.

Additional comparator: [tariq2016weightednoise](../papers/2016-tariq-weighted-noise-shaping.md) — Prepared receiver-weighted filter design; deterministic and statistical norms differ, with a critical PDF-sign erratum.

Additional comparator: [keung2026errorfeedback](../papers/2026-keung-error-feedback-design.md) — Metric-aware causal feedback and joint rotation; fixed-statistics optimum differs from finite-grid runtime guarantees.

Additional comparator: [xia2025sdqllm](../papers/2025-xia-sdq-llm.md) — Prepared oversampled weights require live activation expansion; recurrence and physical costs need separate checks.

Additional comparator: [anonymous2026retainedstate](../papers/2026-anonymous-retained-state-kv-certificates.md) — Secondary-only lead on retained receipts and adaptive value pages; primary guarantees remain unverified.

Additional comparator: [korakitis2026fastqjl](../papers/2026-korakitis-fast-qjl.md) — Fast Gaussian-compatible sketches; dependent rows and dimension restrictions require separate hardware-size checks.

Additional comparator: [benbasat2026turboquanteden](../papers/2026-ben-basat-turboquant-eden-comparison.md) — Scale and residual-estimator comparisons supply stronger controls; reported accuracy does not establish hardware dominance.

Additional comparator: [zandieh2025turboquant](../papers/2025-zandieh-turboquant.md) — Explicit QJL residual correction; unbiased inner products differ from MSE and paid fixed-array execution.

Additional comparator: [vargaftik2022eden](../papers/2022-vargaftik-eden.md) — Established live rescaling and rotated quantization; sender independence and exact-scale assumptions limit transfer.

Additional comparator: [zandieh2024qjl](../papers/2024-zandieh-qjl.md) — Asymmetric Gaussian sign sketches; distinguish iid theory, practical orthogonalization and finite hardware formats.

Additional comparator: [doshi2010functional](../papers/2010-doshi-functional-compression.md) — Established function-preserving coding foundation; distinguish asymptotic rates from fixed-width hardware contracts.

Additional comparator: [gao2025modiff](../papers/2025-gao-modulated-diffusion.md) — Compensated temporal quantization with two retained states; finite arithmetic and cache costs remain explicit.

Additional comparator: [zeng2026samplingaware](../papers/2026-zeng-sampling-aware-quantization.md) — Prepared mixed-order trajectory alignment; solver-aware quantization is established, not autonomous hardware control.

Additional technical disclosure: [activation prediction](../papers/2022-chong-activation-prediction.md) — Adaptive residual modes and signaling are established comparators.

Additional comparator: [ViM-Q](../papers/2026-lyu-vim-q.md) — FPGA live token maxima and scale FIFOs alongside prepared smoothing; hardware quantization alone is established.

Additional mathematical comparator: [conway1982latticedecoding](../papers/1982-conway-sloane-lattice-decoding.md) — Known D_n parity correction and coset decoding; a transformed coefficient box needs separate bounded checks.

Additional technical disclosure: [gong2021winogradcalibration](../papers/2021-gong-winograd-calibration.md) — Calibrated transformed-domain scales and FP32 quantize/dequantize operations; distinguish live integer transforms and exact path compatibility.

Additional comparator: [QuaRot](../papers/2024-ashkboos-quarot.md) — Check the transform axis, affine parameters and physical cost of the unfused operations.

Additional comparator: [Sparse quantization neural network coding mode identification method and system](../papers/2021-zhou-bit-bottleneck-patent.md) — Training-derived sparse bit coefficients with disclosed accelerator integration; distinguish prepared masks from live mode selection.

Additional comparator: [FRI-MxMoE](../papers/2026-qi-fri-mxmoe.md) — Sparse calibrated error/cost interpolation and dual-price allocation; offline preparation, live decisions and discrete optimality require separate evidence.

Additional comparator: [feinberg2018scientific](../papers/2018-feinberg-memristive-scientific.md) — Crossbar complement recovery, precision scheduling and modeled ADC limits; no digital-bus energy transfer.

Additional comparator: [anonymous2026attentionsigmadelta](../papers/2026-anonymous-attention-sigma-delta.md) — Disclosure abstract: fixed-scale tile quantization and tile-shaped error feedback; proof unread.

Additional comparator: [zhang2025sageattention2](../papers/2025-zhang-sageattention2.md) — Runtime INT4/FP8 attention, instruction-layout quantization and separate FP32 accumulation.

Additional comparator: [BitSys](../papers/2026-liu-bitsys.md) — Runtime precision/channel configuration requires explicit accumulator and output-interface accounting.

Additional technical disclosures: [lossless hardware compression](../papers/2025-subramanian-lossless-hardware-compression.md) and [partial-sum compression](../papers/2024-li-partial-sum-compression.md). Treat these as technical prior art, not measured implementations.

Additional comparator: [ZFPe](../papers/2022-lim-zfpe.md) — FPGA activation compression and burst arbitration.

Additional comparator: [Efficient Quantization Training with Stochastic Rounding via Structured Subspace Randomness](../papers/2026-wang-s3r.md) — Training shares per-token thresholds and corrects realized mean error; RNG/VPU costs and induced covariance matter.

Additional comparator: [Stochastic Rounding in Low-Precision Transformer Inference: A Variable-Precision Emulation Study of a Small GPT-2](../papers/2026-chatelain-rounding-inference.md) — Site-dependent rounding in CPU arithmetic emulation; operand quantization, reduction order and final quality require separate controls.

Additional comparator: [The AetherFloat Family: Block-Scale-Free Quad-Radix Floating-Point Architectures for AI Accelerators](../papers/2026-morisaki-aetherfloat.md) — Preprint proposes custom formats and shared training RNG; deterministic inference and limited synthesis/QAT evidence require separate interpretation.

Additional comparator: [NITI: Training Integer Neural Networks Using Integer-only Arithmetic](../papers/2022-wang-niti.md) — Integer training uses dynamic shifts and input-bit pseudo-stochastic rounding; changing-input histograms do not prove conditional independence.

Additional comparator: [Absorbing Quantization Error by Deformable Noise Scheduler for Diffusion Models](../papers/2026-yang-deformable-noise-scheduler.md) — Calibrated noise correction and timestep remapping; distribution preservation is different from trajectory identity.

Additional comparator: [Sound Mixed Fixed-Point Quantization of Neural Networks](../papers/2023-lohar-sound-fixed-point.md) — Offline MILP and interval ranges produce error-bounded fixed-point networks; target arithmetic is part of the proof.

Additional comparator: [Stochastic rounding: implementation, error analysis and applications](../papers/2022-croci-stochastic-rounding.md) — Established stochastic rounding theory and implementations; finite random-bit precision and dependence remain explicit.

Additional comparator: [Quantization Error as a Metric for Dynamic Precision Scaling in Neural Net Training](../papers/2018-taras-quantization-error-dps.md) — Stochastic fixed-point training with live overflow/error feedback; not a current inference contribution bound.

Additional comparator: [AWS Neuron: fused AdaLN, gated residual and FP8 quantization](../papers/2026-aws-adaln-quant.md) — Trainium fused gated residual/norm and live row FP8 packing; separate BF16 residual and explicit scale tail.

Additional comparator: [A tail inequality for quadratic forms of subgaussian random vectors](../papers/2012-hsu-quadratic-tail.md) — Known subgaussian quadratic-form tail bounds; explicit probability assumptions for randomized numerical controls.

Additional comparator: [TMPDiff](../papers/2026-lewandowski-tmpdiff.md) — Offline calibrated temporal precision schedules, additive-error approximation and adaptive bisection search.

Additional comparator: [6Bit-Diffusion](../papers/2026-su-sixbit-diffusion.md) — Calibrated previous-block-change predictor, live NVFP4/INT8 routing, outlier refresh and residual caching.

Additional comparator: [AutoEMatic](../papers/2026-ramachandran-autoematic.md).

Reviewed: **2026-11-08**. Six new full-text focused notes and two explicitly
pending full-text records; shared diffusion and energy sources are reused.

## Distinctions that define the research question

[Output-constrained source coding](../papers/2015-saldi-output-constrained-coding.md)
already connects prescribed reconstruction distributions, expected distortion
and limited common randomness. Its asymptotic iid setting does not itself
specify a finite controller or short matrix-argument container; those differences
need a concrete mechanism and cost comparison, rather than a novelty claim
based on a different application.

Runtime quantization has several separate meanings:

1. executing a fixed conversion rule on current activations;
2. deriving scales from live values;
3. selecting the numerical format or bit width;
4. choosing the policy autonomously in hardware.

A programmable kernel can perform the first three. Our intended research
emphasizes the fourth, with causal information and a hardware cost budget.
A precision-scalable array alone does not establish autonomous decision-making.

## Evidence map

| Source | Role | What must remain distinct |
|---|---|---|
| [VS-Quant](../papers/2021-dai-vs-quant.md) | Vector scaling and hardware overhead | Calibration versus live conversion |
| [5 nm prototype](../papers/2022-keller-vector-scaled-accelerator.md) | Physical low-bit inference support | Whole design versus activation-only benefit |
| [ZeroQuant](../papers/2022-yao-zeroquant.md) | Runtime software baseline | Kernel execution versus hardware policy |
| [MX](../papers/2023-rouhani-microscaling.md) | Shared-scale formats | Representation block versus execution tile |
| [ADiP](../papers/2026-abdelmaksoud-adip.md) | Reconfigurable systolic datapath | Supported precision versus its selection rule |
| [Finer Better?](../papers/2026-fasoli-microscaling-limits.md) | Scale-format limitations | More groups versus representable scales |
| [ViDiT-Q](../papers/2025-zhao-vidit-q.md) | Diffusion quality and execution baseline | Dynamic values versus offline sensitivity choices |

[DRQ](../papers/2020-song-drq.md) is now reviewed from an author-uploaded full
text: live regional selection uses prepared thresholds and a variable-speed
array. [Drift](../papers/2024-liu-drift.md) remains a full-text dependency.
Dynamic activation quantization alone is not a novelty claim.

## The hardware-realistic decision point

For every candidate, define the values already available, the state retained,
and the deadline for issuing the affected computation.

A measured current-block maximum requires seeing the relevant block. Viable
implementations might buffer it, make a prepass, reuse statistics already
available at a producer, or predict a conservative range. Each option has
different latency, traffic, and failure behavior.

Distinguish three granularities:

- **statistics group:** values summarized together;
- **quantization group:** values sharing a representation/scale;
- **execution tile:** the physical matrix operation and its shared mode.

They may differ. A policy that picks separate widths for groups inside one
tile needs hardware support for that mixture, separate execution, or promotion
to a common mode. Include the cost of that reconciliation.

## Representation and arithmetic

For symmetric integer quantization, an initial reference can use:

```text
q = clamp(round(x / s), q_min, q_max)
x_hat = s * q
```

Specify rounding, clipping, signed range, zero handling, scale representation,
and exceptional values. This is an experimental reference definition, not a
new algorithm.

For A and B partitioned along K, independently scaled integer products must
be rescaled before being combined into one numerical output. Scale generation
and application are part of the computation, not free annotations.
[MX](../papers/2023-rouhani-microscaling.md) motivates that representation
contract; [scale-format analysis](../papers/2026-fasoli-microscaling-limits.md)
warns against assuming that small groups remove all numerical problems.

Hold weight handling fixed while studying runtime activations. Weight
quantization methods can be baselines or dependencies, without becoming the
research contribution.

## First algorithm comparison

This is a proposed portable experiment:

- fixed calibrated activation scales;
- current-group measured range with fully charged buffering/prepass;
- conservative predicted range with the same allowed hardware state;
- adaptive precision with an explicit promotion/fallback rule;
- an offline oracle, labeled unattainable at runtime, to bound potential benefit.

Actually replace operands in the forward pass. Compare final task quality,
clipping incidence, precision distribution, physical issued work, metadata,
conversion, and fallback overhead. A low local MSE does not establish full-model
validity.

Use the same supported format modes and numerical execution contract for every
policy. Only then investigate whether a different block layout improves results.

## Research implications and limits

The useful candidate question is whether a particular causal policy can improve
the quality–energy trade-off after its complete hardware cost is included.
That question still requires experiments and a deeper competitor comparison.

The [2026 energy study](../papers/2026-chung-where-joules-go.md) reinforces the
need to measure the complete execution path. No energy saving follows merely
from selecting fewer bits.

## Additional input-dependent precision baselines

Supplement reviewed **2026-11-14**, using the September corpus as discovery
leads and rechecking original methods.

[CADyQ](../papers/2022-hong-cadyq.md) chooses feature precision from a trained
patch/layer selector. [NAWQ-SR](../papers/2023-venieris-nawq-sr.md) instead
prepares wordlengths offline and measures ranges at runtime for selected layers.
Its deployment is evidence for a runtime framework, not automatically a
hardware-autonomous bit selector.

[Dynamic ResQ](../papers/2023-abati-resq.md) uses a local output-error bound
to choose activation precision for temporal residuals. Error-derived runtime
selection therefore already has relevant prior art. A future contribution must
specify what differs in observations, bound, physical granularity, or cost,
then demonstrate full-model quality.

Do not replace these distinctions with the older report's blanket labels for
runtime adaptation. Preserve preparation and model changes in comparisons.

## Additional activation-quantization mechanisms

Supplement reviewed **2026-11-15**; source versions and focused reading scopes
are recorded in the canonical notes.

[FGMP](../papers/2025-hooper-fgmp.md) is a hardware-backed live precision
baseline. [AQuant](../papers/2023-li-aquant.md) changes activation rounding.
[IGQ-ViT](../papers/2024-moon-igq-vit.md) changes group membership per instance.
Compare their decision/action boundaries separately; output-error awareness,
sensitivity weighting, and dynamic grouping are established ingredients.

## Probabilistic range prediction

Supplement reviewed **2026-11-15**. [Santini et al.](../papers/2025-santini-probabilistic-quantization.md)
predict output ranges from live inputs and weight statistics using a surrogate
model. Its interval parameters are calibrated; keep that preparation distinct
from runtime measurement and from precision selection.

## Search record

Web searches on **2026-11-08** covered dynamic region/distribution quantization,
DRQ, Drift, VS-Quant, the 5 nm vector-scaled prototype, ZeroQuant, microscaling,
ADiP, and scale-format limits. Full texts were read selectively for grouping,
conversion, datapaths, and evaluation. Versions are pinned in the notes.

Drift metadata was checked using
[Crossref's publisher-deposited record](https://api.crossref.org/works/10.1145%2F3649329.3655986);
publisher access failed again on **2026-11-22**. DRQ was initially metadata-only;
the author-uploaded full text was accessed and the canonical review upgraded on
that date. Reading status remains distinct for the two papers.

This targeted corpus is not exhaustive. No new algorithm, measurement, or
novelty conclusion is established here.

## Mechanism-level scope audit

Supplement reviewed **2026-11-22** from pinned primary texts. A broad title
is insufficient to classify an activation policy.

| Source | Live decision | Prepared information / observed boundary |
|---|---|---|
| [DSTAR](../papers/2026-zhang-dstar.md) | Differential group precision from live maxima | Dataset-profiled base/thresholds; attention mask preparation |
| [APT](../papers/2026-yoo-apt.md) | Input-dependent skip/precision masks | Per-model offline head/timestep statistics |
| [ShatterQuant](../papers/2026-walczak-shatterquant.md) | Executes heterogeneous weight blocks | Prepared weight widths; activations fixed at 8 bits |
| [Runtime-certified attention](../papers/2026-calver-runtime-certified-attention.md) | Local bounds, promotion and fallback | Compressed KV plus retained FP16 originals and scoring pass |

These are observed mechanism differences, not proof that a specialized
activation-selection problem is new. Compare full preparation, observation,
execution and quality assumptions; count fallback work.

## Product-aware rounding versus affordable runtime selection

Supplement reviewed **2026-11-22**. [Product-aware rounding](../papers/2026-sao-product-aware-rounding.md)
optimizes coordinated decisions on fixed grids. Its factorization/optimization
cost is explicit; do not mistake a dynamic numerical construction for an
energy-saving streaming hardware rule.

## Quantizer-dependent sparse assignment is already described

Supplement reviewed **2026-11-22**. [VR-SparseQuant](../papers/2026-khaki-vr-sparsequant.md)
selects quartet contributions by reconstruction-error reduction and calibrates
scale ratios against output error. Fixed-scale gain ranking alone must not be
claimed as a new joint precision/sparsity mechanism.

## Decision placement and implementation evidence

An established offline algorithm does not exclude a distinct online hardware
contribution. Compare preparation, current inputs, decision logic, dataflow and
total cost separately. GPU execution, architecture proposals, RTL/synthesis,
FPGA tests and fabricated silicon are different evidence levels.

[FGMP](../papers/2025-hooper-fgmp.md) includes a live precision PPU and synthesized
hardware. [M-ANT](../papers/2025-hu-m-ant.md) combines streaming statistics with
prepared mappings. [Adana](../papers/2026-geng-adana.md) describes an approximate
online metric and dedicated engine; its reviewed evidence is abstract/slides.
An absent public RTL repository does not prove absence of an implementation.

FGMP's PPU cost is amortized after logical reductions and through sharing.
Its reported overhead cannot be transferred using only a physical array's
tile dimensions; distinguish logical reduction length, utilization and ports.

## Speculation can target conversion energy

Supplement reviewed **2026-11-23**. [RAELLA](../papers/2023-andrulis-raella.md)
combines prepared weight transformations with live speculative input slicing
and selective ADC recovery. The reviewed crossbar still executes recovery,
with successful ADC columns gated. This is a concrete example of online
hardware control whose energy benefit is not equivalent to skipped matrix
cycles, and whose analog cost structure cannot be assumed for digital arrays.

## Source representation and live range scope

Supplement reviewed **2026-11-23**. [MicroQonv](../papers/2026-facq-microqonv.md)
aligns source microscaling with convolution lowering. The
[CNN-LSTM ASIC](../papers/2026-chen-sleep-dynamic-quantization.md) measures live
LSTM/MLP input ranges while keeping CNN ranges and layer bit widths prepared.
Specify runtime range selection, representation lifetime and prepared choices
separately; neither paper establishes every possible live tile controller.

Rechecked **2026-11-30**: the CNN-LSTM design also requantizes outputs before
storage and packs channels according to precision. Its online scale/zero-point
updates must not be described as online selection of layer bit widths. The
observer's extrema-based textual description does not establish a particular
histogram-tail or outlier-routing algorithm.

## Range-aware hardware and error-feedback scope

Supplement reviewed **2026-11-23**. [BFP-CIM](../papers/2024-chang-bfp-cim.md)
combines input-dependent rounding, exponent grouping and zero skipping in a
hardware design. Its uint8 front-end and collection of a tensor maximum remain
part of the representation contract. [Dither NN](../papers/2019-ando-dither-nn.md)
provides spatial residual feedback with hardware and trained models.
[Error Diffusion](../papers/2024-khodamoradi-error-diffusion.md) instead adjusts
weights on calibration inputs while accounting for inherited activation error.
These are different preparation/execution mechanisms; compare their actual
runtime state and model assumptions rather than grouping them by the word
“dynamic” or “diffusion.”

## Noise-shaping and lossless widening comparison boundaries

Supplement reviewed **2026-11-23**. [PREFILT](../papers/2025-makhov-prefilt.md)
relates quantization noise to subsequent filtering, with input preprocessing,
a bypass and quantization-aware training. [Minami et al.](../papers/2020-minami-noise-shaping.md)
already study data-informed diffusion-filter design for weights; only their
abstract was reviewed. Together with [DitherNN](../papers/2019-ando-dither-nn.md),
these rule out treating generic spatial error feedback as a new principle.
Distinguish the quantized object, coefficient-selection information, live state,
training requirements and actual implementation before claiming a contribution.

[DeepSeek-V4 Section 5.2.1](../papers/2026-deepseek-v4-scale-widening.md) describes
losslessly absorbing FP4 subblock scales into wider FP8 operands when scale
ratios permit. Live activation selection and INT-lane representability have
different contracts, but lossless scale absorption itself is established.

## Conditioning-aware runtime policies

Supplement reviewed **2026-11-23**. [QLIP](../papers/2025-lee-qlip.md) is direct
prior art for prompt-dependent precision selection at inference, with offline
training/calibration. [TFMQ-DM](../papers/2024-huang-tfmq.md) separates temporal
conditioning reconstruction and activation calibration; its
[extension](../papers/2025-huang-temporal-features.md) includes offline strategy
selection and cached features. Distinguish a live decision from the way its
parameters are obtained. Replacing prepared sensitivity with live scalar
statistics is a comparison axis, not by itself evidence of novelty or energy gain.

## Image-decoder quantization and receiving-consumer scope

Supplement reviewed **2026-11-23**. [PassionSR](../papers/2025-zhu-passionsr.md)
quantizes both UNet and VAE using calibrated learned boundaries and channel
transformations. Low-bit decoding alone is not an unexplored application;
its offline parameter fitting must be distinguished from live source-group
conversion or hardware policy selection. Separately evaluate decoder-only
and complete-pipeline quality, with fixed conditions and component coverage.

Supplement reviewed **2026-11-23**: the English abstract of
[Tsubone et al.](../papers/2024-tsubone-training-data-noise-shaping.md) describes
training-data-dependent weight error redistribution. This adds a comparator
for adaptive noise-shaping claims; its full method remains a reading dependency.
Prepared weight correction and causal live activation feedback are distinct.

## Coordinated activation rounding and reusable source copies

Focused supplement **2026-11-24**. [Product-aware rounding](../papers/2026-sao-product-aware-rounding.md)
already coordinates dynamic rounding through receiving-product geometry. Its
Section8.2 explicitly isolates shared activation copies across output blocks;
separate per-block low ranks do not solve that reuse problem. Reduced-state
feedback needs independent accuracy, tail-error and full-network validation.
[AQuant](../papers/2023-li-aquant.md) instead learns shared border parameters
from calibration. Runtime execution and parameter preparation must be separated.

Focused hardware supplement **2026-11-24**: [Adana](../papers/2026-geng-adana.md)
uses a counter-based online metric and dedicated quantizer. [HAP](../papers/2026-luo-hap.md)
losslessly narrows existing activation codes and explicitly schedules dynamic
zero-point correction and bounded precision matching. These mechanisms are
prior art even when their calibrated setup or bit-serial mapping differs from
a proposed live BF16 source converter.

## Quantized convolution transforms

[Tap-wise Winograd](../papers/2022-andri-tap-wise-winograd.md) provides a
training/calibration-based hardware comparator; its prepared scales are distinct
from current-block range decisions. Reviewed **2026-11-24**.

## Transform and geometry comparators

Supplement reviewed **2026-11-24**. [Channel balancing](../papers/2022-chikin-winograd-balancing.md),
[quantization-friendly transforms](../papers/2024-protsenko-quantization-friendly-winograd.md)
and [Wino Vidi Vici](../papers/2024-mori-wino-vidi-vici.md) distinguish calibration,
model-independent preparation and training. [Concentration–alignment analysis](../papers/2026-federici-concentration-alignment.md)
provides a direct geometry comparator at abstract-reading scope. These broad
connections are established; a new live mechanism needs a specific difference
and matched numerical/cost evidence. Individual records state reading limits.

## Which parts are actually online?

Focused synthesis **2026-11-24**, using the reading scopes in the canonical
records below. A runtime decision and the preparation of its parameters are
different axes; the word “dynamic” alone does not identify either one.

| Work | Live operation | Prepared information / restriction | Hardware comparison boundary |
|---|---|---|---|
| [Channel balancing](../papers/2022-chikin-winograd-balancing.md), §§3–6 | Current transformed-input maximum and activation scale in the dynamic variant | Channel-balancing coefficients; calibrated or trained setup is separate | Live Winograd scales are already explicit; this reading does not establish a bounded streaming product-error controller. |
| [Group-wise Winograd](../papers/2025-pan-group-quantized-winograd.md), §§3–4 | Group activation min/max and quantization | Offline transform-scale optimization using synthetic inputs | Data-free is not preparation-free; CPU kernels do not establish array ports or energy. |
| [Tap-wise Winograd](../papers/2022-andri-tap-wise-winograd.md), §§III–IV | Dedicated transform/quantization execution | Trained/calibrated tap-wise scales | Actual hardware pipeline and producer/consumer rate matching are established prior art. |
| [Product-aware rounding](../papers/2026-sao-product-aware-rounding.md), AppendixB and §8.2 | Coordinated rounding on fixed grids | Receiving geometry and the algorithm's rank/null-space construction | Shared source representations and error-state completion already exist; a bounded hardware approximation cannot inherit the full method's certificate. |
| [Adana](../papers/2026-geng-adana.md), Algorithm2 and §5 | Group subtype selection using integer/half-step counters | Quantizer design and group-format rules | A small candidate set and an inexpensive online metric already have dedicated hardware treatment. |
| [HAP](../papers/2026-luo-hap.md), §§3–4 | Lossless narrowing of existing integer codes and dynamic correction | Initial calibrated intervals; profiled enablement | Correction work, precision matching and bit-serial scheduling are explicitly costed, not free. |
| [WINS](../papers/2025-park-wins.md), §§4–5 | Execution of prepared sparse transformed matrices | Weight pruning, fine-tuning and layer-strategy selection | “Adaptive” layer preparation is not evidence of per-input activation decisions; sub-GEMM balance is an established implementation concern. |

These distinctions leave implementation questions open without erasing existing
algorithms. A software algorithm without a matching hardware implementation can
still motivate hardware research. Conversely, moving an existing method into a
quantizer does not establish a new rounding principle. A concrete comparison
must identify the state, coefficient precision, observation granularity, output
reuse, causality, buffering and error/cost claim being changed.

A further deduction is that fixed weights may permit preparing some receiving
geometry once. Whether a specific method still factorizes a live fractional
subproblem depends on its construction. Neither “all preparation is offline” nor
“every activation requires a new SVD” is a valid conclusion for the entire family.

## Quantized transform placement, 2026-11-30

[Pan et al., equations14–16](../papers/2025-pan-group-quantized-winograd.md)
already quantize spatial inputs, transformed operands and inverse-transform
inputs, using live group ranges with learned transform-scale preparation.
Pre-transform quantization is therefore a baseline. Compare the actual
integer graph, scale alignment and traffic rather than placement alone.

## Detecting width is not selecting a new numeric grid

Supplement reviewed **2026-11-30**. [DPRed](../papers/2018-delmas-dpred.md)
already detects per-group activation precision in hardware and combines width
metadata, sparsity masks and compressed transfers. Distinguish lossless
narrowing on an existing fixed-point grid from choosing the scale/bitwidth of
a lossy BF16 activation conversion. Reconstructed local width and bit-serial
execution are separate costs and capabilities.

## Reduced source widths before INT8 transforms

Screened **2026-12-01**, abstract only. [Kim et al.](../papers/2021-kim-mobile-int8.md)
already describe INT4 weights and INT6 inputs for INT8 F2 Winograd on mobile
GPUs. A narrower source range alone is not a new algorithm. The available
institutional abstract does not determine its range-observation policy or
support any claim about exact causal-video switching.

## Adaptive formats and prepared layer decisions

Reviewed **2026-12-01**. [DyBit, Section III](../papers/2023-zhou-dybit.md)
separates value-dependent encoding and runtime configurable hardware from
searched/QAT layer bitwidths. Distinguish those three meanings of dynamic;
its array-boundary codecs and resource reuse are relevant hardware baselines.

## Integer-only dynamic precision transitions

Reviewed **2026-12-01**. [DQT, Sections 4–5](../papers/2026-shalby-dqt.md)
already combines cheap nested-integer shifts with learned per-input layer
width decisions. Training/prepared scales and its rounding contract are
separate from untrained live source-range selection. A dequantization-free
transition alone is not a new inference algorithm.

[Nearly Lossless Adaptive Bit Switching](../papers/2025-huang-double-rounding.md),
Section 3, also stores integer representations for later precision changes.
Its joint-QAT outcome should be compared separately from a bitwise
raw-activation rounding contract or a live hardware range controller.

## Live integer compression after a prepared quantizer

Reviewed **2026-12-01**. [QuaRTZ](../papers/2025-kim-quartz.md), Sections 3–4,
already combines prepared diffusion quantization with live subgroup shifts
and packed INT4 payload. Distinguish lossless width detection from its lossy
truncation, and its subgroup accumulation scales from a physical K256 INT8
interface. Flag, shift and register costs are part of the comparison.

## Pre-transform range scaling is already established

[Yao et al.](../papers/2022-yao-range-scaled-winograd.md), reviewed2026-12-01,
already train A7 and restricted weight ranges to enable integer F(2,3).
A live proposal must distinguish source-range selection and receiving-path
legality from these prepared QAT scales; narrowing inputs alone is not new.


## Exact residue-domain integer filtering

[Liu and Mattina 2020](../papers/2020-liu-residue-winograd.md) is a strong baseline for large-tile integer Winograd without transform clipping. Multiple residue products and a sufficient signed reconstruction range are required; include modular conversion, additional weight planes, buffering and reconstruction rather than counting only the smaller transform grid.

## Joint runtime quantization and caching

Reviewed **2026-12-01**. [QuantCache: Adaptive Importance-Guided Quantization with Hierarchical Latent and Layer Caching for Video Generation](../papers/2025-wu-quantcache.md): QuantCache is an existing content-dependent activation-bit allocation baseline.

## Video KV-cache quantization comparator

Reviewed **2026-12-01**. [Quant VideoGen: Auto-Regressive Long Video Generation via 2-Bit KV-Cache Quantization](../papers/2026-xi-quant-videogen.md): Quant VideoGen is indexed with abstract-only reading scope.

## Online rotations with prepared layout

Reviewed **2026-12-01**. [Online Temporal Rotations for 2 Bit KV-Cache Quantization in Video Diffusion Transformers](../papers/2026-lucas-temporal-rotations.md): TRQ fits angles online but selects tree layouts using calibration.

Reviewed **2026-12-01**. [Tuncer et al.](../papers/2026-tuncer-quantized-keys-bias.md)
derive a runtime attention-score bias correction from key quantization steps
and query squared norms. This is an existing receiving-operation-aware
alternative to minimizing tensor MSE. Uniform independent noise is an
assumption; grouped reductions and score updates need hardware accounting.
It does not directly correct ordinary convolution outputs.

Reviewed **2026-12-01**. [Chiplet aware adaptable quantization](../papers/2024-sheikh-chiplet-adaptable-quantization.md): Producer-side previous-statistic quantization is existing hardware disclosure. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-01**. [CacheQuant: Comprehensively Accelerated Diffusion Models](../papers/2025-liu-cachequant.md): Joint caching/quantization error optimization precedes a new controller. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-01**. [Q&C: When Quantization Meets Cache in Efficient Image Generation](../papers/2025-ding-quantization-meets-cache.md): Cache/quantization variance compensation already has calibrated baselines. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-01**. [QBasicVSR: Temporal Awareness Adaptation Quantization for Video Super-Resolution](../papers/2025-zhang-qbasicvsr.md): Temporal bit adaptation mixes runtime decisions and calibrated layer factors. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-01**. [Dynamic Network Quantization for Efficient Video Inference](../papers/2021-sun-dynamic-video-quantization.md): Frame-dependent precision selection has trained-policy baselines. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-01**. [Asymmetric quantization of multiple-and-accumulate operations in deep learning processing](../papers/2019-lin-asymmetric-mac.md): Hardware asymmetric MAC and explicit Winograd offset correction precede a new range selector. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-01**. [Method and apparatus for efficient winograd convolution](../papers/2021-lg-efficient-winograd.md): Winograd affine parameters and QAT without bit expansion are existing disclosure. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-02**. [elarar2025mixedaccumulation](../papers/2025-el-arar-mixed-accumulation.md): Low-precision first pass, output-based sensitivity estimates and selective higher-precision recomputation already exist.

Reviewed **2026-12-02**. [lam2020precisionbatching](../papers/2020-lam-precision-batching.md): Runtime-selectable bit-plane execution with offline precision search; no autonomous current-block error controller.

Reviewed **2026-12-02**. [Pan, Tuzi and Gope: quantized Winograd disclosure](../papers/2026-pan-quantized-winograd-patent.md) separates prepared transform scales from live activation ranges and matches arithmetic dimensions to integer instructions.


## Calibrated scaling and live approximate-MAC modes — 2026-12-02

[AEMAC](../papers/2026-liu-aemac.md) combines online magnitude dispatch and fixed bias injection with offline-prepared scales/thresholds. Distinguish current-mode selection from autonomous range adaptation; the uniform-error mixture is conditional, not a general output-quality guarantee.


## Searching for Winograd-aware Quantized Networks — 2026-12-02

[Canonical review](../papers/2020-fernandez-marques-winas.md). Prepared Winograd-aware precision/tile/algorithm search; transform overhead and static selection are established. Keep original preparation, error source and cost scope explicit before transferring conclusions.

## Prepared transform families are another baseline

[NOVA](../papers/2025-lohia-nova.md), reviewed 2026-12-02, searches rational
Winograd points without activation calibration. Include alternative verified
transforms before attributing a poor large-tile result to every transform
family. Offline point preparation is distinct from current-input decisions.

## Frequency-wise quantization and preparation

[SFC](../papers/2024-he-symbolic-fourier-convolution.md), reviewed 2026-12-02. The classification evaluation uses calibration and PTQ fine-tuning. Frequency-specific scales do not by themselves establish autonomous current-block precision selection.

## Fixed Point Quantization of Deep Convolutional Networks — 2026-12-02

[Canonical review](../papers/2016-lin-fixed-point-quantization.md). Prepared statistics and approximate noise propagation underpin analytical bit allocation; not a current-block hardware guarantee. Reading scope and preparation/runtime distinctions are recorded there.

## Understanding LLM Quantization through Activation-Guided Compensation and Orthogonal Residuals — 2026-12-02

[Canonical review](../papers/2026-narita-activation-guided-residuals.md). Exact compensation/residual split and second-moment scaling; backpropagation-free preparation still uses calibration. Reading scope and preparation/runtime distinctions are recorded there.

## SaturQ: Saturation-Aware Mixed-Precision Quantization — 2026-12-02

[Canonical review](../papers/2026-hill-saturq.md). Calibrated nonlinear damage prediction and allocation; activation interactions challenge additive error budgets. Reading scope and preparation/runtime distinctions are recorded there.

## Paired-input runtime control

[Coffee](../papers/2026-chen-coffee-elastic-precision.md): calibrated online estimation and selection.

## Residual dynamics and precision placement

[DynamicPTQ](../papers/2026-zhao-dynamicptq.md): calibrated layer-width placement differs from per-token ranges and an online current-block width selector.

- [`ware2024winogradconversion`](../papers/2024-ware-winograd-conversion-pipeline.md): Hardware exponent search and buffered integer Winograd conversion.


## Current FP8 comparison baseline — 2026-12-03

[NVIDIA current/blockwise/MXFP8 recipes](../papers/2026-nvidia-current-block-fp8.md)
provide live maximum-based FP8 encoding with tensor,128-value and32-value
scales. Compare these established formats before attributing eight-bit traffic
reduction to a new integer selector. Scale grouping, physical dot-product width,
metadata and partial-rescaling costs must be distinguished. The canonical review
records reading scope and architecture-specific limitations.


## Activation-guided residual refinement — 2026-12-03

[DecDEC](../papers/2025-park-decdec.md): see the canonical review for the
implementation contract and transfer limits.

- [`chang2025inputerrors`](../papers/2025-chang-input-quantization-errors.md): residual sensitivity and normalization; runtime transfer requires a separate contract.

## Randomness quantity and rounding contracts

[Fitzgibbon and Felix](../papers/2025-fitzgibbon-few-bit-stochastic-rounding.md) and
[Lumbroso](../papers/2013-lumbroso-random-bit-sampling.md): see the canonical reviews.

- [Performing Arithmetic Operations on Round-to-Nearest Representations](../papers/2011-kornerup-rn-arithmetic.md): see the canonical review and its comparison limits (reviewed2026-12-04).

- [A Block Minifloat Representation for Training Deep Neural Networks](../papers/2021-fox-block-minifloat.md): see the canonical review and its comparison limits (reviewed2026-12-04).

- [SplitZip: Ultra Fast Lossless KV Compression for Disaggregated LLM Serving](../papers/2026-guo-splitzip.md): see the canonical review and its comparison limits (reviewed2026-12-04).


## Storage versus computation types — 2026-12-04

[Zac](../papers/2019-xiao-zac.md): see the canonical review for established representation-conversion optimization and its runtime-control comparison boundary.


## Nested integer representations — 2026-12-04

[NestQuant](../papers/2025-xie-nestquant.md): see the canonical review for weight nesting, residual-bit precedent and the activation-control comparison boundary.


## Matched pruning/quantization comparison — 2026-12-04

[Kuzmin et al.](../papers/2023-kuzmin-pruning-vs-quantization.md): see the canonical review for the error/compression comparison and limits of transferring weight results to live activation control.

[MINT](../papers/2026-usman-mint.md): see the canonical review for decision timing and arithmetic scope.

[WACT](../papers/2026-lee-wact.md): see the canonical review for calibration, runtime guard and evaluation boundaries.

[DYNASTY](../papers/2023-liu-dynasty.md): see the canonical review for training statistics, decision timing and hardware comparison limits.

[Quark Wan2.2](../papers/2026-yu-quark-wan22.md): see the canonical review for calibration, expert coverage and numerical-versus-native evaluation boundaries.

[LSQ+](../papers/2020-bhalgat-lsq-plus.md): see the canonical review for skewed activation ranges, prepared offsets and runtime-transfer limits.

[GCQ-ViT](../papers/2025-peng-gcq-vit.md): see the canonical review for mean-error correction and its comparison limits.

[Data-Free Quantization Through Weight Equalization and Bias Correction](../papers/2019-nagel-data-free-quantization.md): see the canonical review for mean-error correction and its comparison limits.

[ActNN](../papers/2021-chen-actnn.md): see the canonical review for runtime allocation, activation lifetime and training-versus-inference limits.

- [`sanchezflores2024systolicenergy`](../papers/2024-sanchez-flores-systolic-energy.md): FP16/INT16 FPGA comparison with CPU quantization, selectable partial-sum narrowing and explicit PMBus measurement. Arithmetic type, storage width and current-range control are distinct.

[ASC](../papers/2024-yao-asc.md) already implements live range observation and
L1-selected representations in compression hardware. Separate prepared channel
reordering and endpoint configuration from its genuinely current-block
interpolation decision. Decoder work and block retention must be priced.

[STaMP](../papers/2025-federici-stamp.md) already combines sequence transforms
and mixed activation precision without retraining. Its dynamic range setting
and fixed high-precision token budget must be distinguished from local live
budget policies and from their physical implementation costs.

[tai2023jointactivation](../papers/2023-tai-joint-activation-compression.md): Joint activation dimension/precision search; dynamic branches change during training. Reading scope and limits are in the canonical review.

[shi2026hatq](../papers/2026-shi-hatq.md): Folded transform normalization; distinguish live PTQ ranges, prepared strategies and deployment overhead.

[yang2019dasnet](../papers/2019-yang-dasnet.md): Energy-ranked live activation masks and quantized deployment are existing mechanisms; rate preparation, finetuning, matrix-axis and ranking costs remain explicit.

[wang2026mfsa](../papers/2026-wang-mfsa.md): Shared multi-format dot-product PEs and live block-scale rebasing; separate arithmetic support from autonomous statistics/policy. Scope/assumptions are in the canonical review.

[solimine2026precisionmemory](../papers/2026-solimine-precision-memory.md): Precision-dependent bandwidth, packing and SRAM skew layout can change the ranking of compute-array architectures. Scope/assumptions are in the canonical review.

[StyleGAN2](../papers/2020-karras-stylegan2.md): Moving input-dependent channel gains between activations and weights is established and implemented; current integer weight recoding, context reuse and programming require a separate comparison (reviewed2026-12-04).

[FlashNorm: Fast Normalization for Transformers](../papers/2024-graef-flashnorm.md): Known norm-weight folding, deferred row scaling and bias/centering handling; distinguish finite-precision and graph eligibility. Reading scope and limits are in the canonical review (2026-12-04).

[OrbitQuant: Data-Agnostic Quantization for Image and Video Diffusion Transformers](../papers/2026-lee-orbitquant.md): Calibration-free normalized/rotated codebooks with live token norms; reported products dequantize to BF16, and dynamic AdaLN has a separate path. Reading scope and limits are in the canonical review (2026-12-04).

[Application Aware Tuning of Reconfigurable Multi-Layer Perceptron Architectures](../papers/2018-sanaullah-mlp-tuning.md): Existing streaming maximum search, deferred requantization and coupled buffer/interface costs. Reading scope and transfer limits are in the canonical review (2026-12-05).

[M2XFP: A Metadata-Augmented Microscaling Data Format for Efficient Low-bit Quantization](../papers/2026-hu-m2xfp.md): Online activation refinement, packed metadata and explicit systolic decoder/PE/encoder support. Reading scope and transfer limits are in the canonical review (2026-12-05).

[Gaussian Error Linear Units (GELUs)](../papers/2016-hendrycks-gelu.md): Exact activation definition versus approximations; source-range contracts require separate rounding and graph checks. Scope and inspected sections are recorded in the canonical review (2026-12-05).

[Sigmoid-Weighted Linear Units for Neural Network Function Approximation in Reinforcement Learning](../papers/2017-elfwing-silu.md): Primary SiLU definition for source-range reasoning; distinguish ideal nonlinearities from gated products and hardware approximations. Scope and inspected sections are recorded in the canonical review (2026-12-05).

- Refreshed 2026-12-05: [WiFlow: A Precision-Scalable DNN Training Accelerator Through Winograd Algorithm and Dataflow Co-Design](../papers/2026-wang-wiflow.md). Abstract-only training comparator for precision-scalable Winograd, channel augmentation and hierarchical reuse; detailed live policy unread.

- Refreshed 2026-12-05: [A high-energy-efficiency object detection accelerator based on the winograd algorithm and deep configurable row cache](../papers/2026-xue-winograd-row-cache.md). Publisher snippets: configurable Winograd row buffers and layer-dependent reuse with INT8; exact runtime range/precision policy unread.

- Refreshed 2026-12-05: [A Winograd-Convolution-Based Accelerator on FPGA for Real-time Object Detection with Effective On-chip Buffer Access Patterns](../papers/2025-lee-winograd-buffer.md). Institutional abstract: stride-two Winograd/tile access and PTQ; compare inter-layer layout costs, not just multiplication counts.

- Refreshed 2026-12-05: [Residue number system in a photonic matrix accelerator](../papers/2023-hein-photonic-rns.md). Existing photonic/RNS/optional-Winograd disclosure; no reproduced cost or live residue-policy result.

- Refreshed 2026-12-05: [`lin2021asymmetricmac`](../papers/2021-lin-asymmetric-mac-hardware.md) explicitly discloses two-sided affine Winograd correction in hardware. A current-input legality/cost policy remains a separate question.

[Rethinking Asymmetric Quantization: Hidden Symmetry in Vision Model Weights](../papers/2026-mori-dasq.md): Dense/additive sparse weight quantization and FPGA evaluation are existing; distinguish prepared outliers from live source routing. Reading scope and limits are in the canonical review (2026-12-05).

[S2D: Selective Spectral Decay for Quantization-Friendly Conditioning of Neural Activations](../papers/2026-chavan-spectral-decay.md): Training-time selective spectral conditioning for activation outliers; compare model families and avoid transferring spectral correlations into live guarantees. Reading scope and limits are in the canonical review (2026-12-05).

[Hardware-Friendly Quantization via Outlier Scaling in Convolution-Attention-Based Hybrid Networks](../papers/2025-kim-hybrid-outlier-scaling.md): Abstract-level hybrid vision PTQ/outlier scaling and objective-based power-of-two approximation comparator; runtime implementation unread. Reading scope and limits are in the canonical review (2026-12-05).

- Refreshed2026-12-05: [`cao2025hmsa`](../papers/2025-cao-hmsa.md): Architecture-equivalent precision selection is prior art; the examined policy chooses and requantizes layers before deployment.

- Refreshed2026-12-05: [`wong2021bfpwinograd`](../papers/2021-wong-bfp-winograd.md): Related thesis Section5.1 evaluates without retraining/calibration; calibration-free integer Winograd is established, not an unexplored generic combination.


- [Unified Hessian-guided PTQ](../papers/2026-toftrup-unified-hessian-ptq.md)
  separates current-input scales from calibrated clipping and sensitivity.

- [OCP Microscaling Formats (MX) Specification, Version 1.0](../papers/2023-ocp-microscaling-specification.md): MX numeric semantics leave physical scale placement and detailed scale-selection algorithms open; separate scale planes are a required comparator.

- [CUTLASS block-scaled scale layout](../papers/2026-nvidia-cutlass-scale-layout.md): Existing quantizer-produced swizzled scale storage with explicit padding; distinguish producer obligations from API tags and target banking.

- [ProgressiveNN](../papers/2021-suzuki-progressivenn.md): distinguish prepared entropy control from local certified refinement.

- [BitFair](../papers/2026-li-bitfair.md): trained ReLU-zero prediction; post-layout evidence, not fabricated-silicon measurements.

- [Adaptive Ozaki](../papers/2026-carson-ma-adaptive-ozaki.md): established bound-driven splitting; see comparison limits.

- [li2021lowino](../papers/2021-li-lowino.md): Calibrated materialized-T and fused conversion baseline.

- [rojkov2026gainranging](../papers/2026-rojkov-gain-ranging-mac.md): Live exponent normalization and modeled conversion costs.

- [hong2025adaptiveadc](../papers/2025-hong-adaptive-adc.md): Software Lloyd–Max preparation, programmed thresholds and paired-ADC boundary refinement; no current-block update loop demonstrated.


## LUT preparation and live correction boundary — 2026-12-06

[OASIS](../papers/2026-wu-oasis.md) combines prepared centroids with live
hardware outlier detection and compensation; do not classify the full system
as offline. [Omni-LUT](../papers/2026-tsai-omni-lut.md) is screened only,
so its detailed runtime contract remains an explicit full-text follow-up.


## Token-wise adaptive hardware comparator — 2026-12-06

See [LightNobel](../papers/2025-han-lightnobel.md) for preparation/runtime boundaries.

[Sparse/outlier hardware disclosure](../papers/2024-shafiee-sparse-outlier-hardware-disclosure.md) establishes hardware processing of activation HIGH parts; an autonomous FP32 range-to-policy controller is a separate question.

[QUQ](../papers/2024-geng-quadruplet-uniform-quantization.md) is a fixed-length
piecewise-format comparator with explicit decoder/product-shift support. Its
calibrated range parameters differ from an autonomous current-row controller.

[FlexiQ](../papers/2026-kim-flexiq.md) combines prepared channel/layout choices
with live workload-driven precision ratios and optional online bit extraction.
Separate those runtime mechanisms from autonomous current-row selection.


## Automatic assignment and its interaction boundary — 2026-12-06

[NVIDIA AutoQuantize](../papers/2026-nvidia-autoquantize.md) prepares assignments
using gradient-weighted output errors and an effective-weight-bit ILP budget.
It explicitly identifies joint quantization effects and hardware costs as open
extensions. Distinguish this calibrated search from cheap current-row control;
its score and bit budget are not universal accuracy or physical-energy bounds.


- [Integer-exact microscaling](../papers/2026-kang-integer-exact-microscaling.md): prepared-weight scale folding; distinguish live-activation control and simulated bypass.

- [Boldo and Melquiond](../papers/2008-boldo-rounding-to-odd.md): established round-to-odd intermediates; verify the exact downstream rounding contract before reusing a compact carrier.

- [Diff4Diff](../papers/2026-bich-diff4diff.md): fixed, unfitted CFG mean/difference coordinates already exist; paired-source availability and hardware costs remain explicit.

- [GCBT](../papers/2026-jiang-gcbt.md): calibrated guidance-aware branch rotations are prior art; current-block adaptation and its cost need separate evidence.

- [GAMP](../papers/2026-shafi-gamp.md): offline guided-output activation allocation; distinguish gap-only, branch-wise and final guided metrics, and test actual fixed-width controls.

Additional comparator: [Stochastic precision](../papers/2026-jin-stochastic-adaptive-quantizer.md).

Additional comparator: [zou2026mixfp4](../papers/2026-zou-mixfp4.md).

Additional comparator: [jang2025blockdialect](../papers/2025-jang-blockdialect.md).

- Hardware monitoring comparator: [Padaki2014](../papers/2014-padaki-hardware-range-monitor.md), reviewed2026-12-06.

- Refreshed2026-12-06: [`abati2023resq`](../papers/2023-abati-resq.md), equations9–11 and Appendix8: current norm-surrogate selection avoids candidate receiving convolutions, with calibrated quantizers and adjacent-precision stopping. Fixed-precision Snapdragon-NPU simulation is additional hardware evidence, not a measured cost for another window controller.

Additional comparator: [koo2024opal](../papers/2024-koo-opal.md).

Additional comparator: [chen2025oalama](../papers/2025-chen-oa-lama.md).

[Oiso](../papers/2026-zou-oiso.md) separates prepared thresholds from live aligned dual-exponent encoding; compare regular delivery with sparse-repair state.

[OffQ](../papers/2026-wang-offq.md) uses calibrated rotations/grouping and online offset absorption; recentering alone is insufficient novelty.

[SPS](../papers/2022-huang-structured-precision-skipping.md) establishes budget-aware trained precision skipping; inspect full scheduling before stronger comparisons.

[Stimpack](../papers/2023-kal-stimpack.md) already adapts inference precision to service load with on-chip conversion; detailed queue rules remain unread.

[LT-OAQ](../papers/2025-xu-ltoaq.md) combines learned thresholds, online outlier coding and systolic PE fusion; compare training policy and live hardware separately.

- [`habi2020hmq`](../papers/2020-habi-hmq.md): Learned power-of-two thresholds and memory-constrained activation bit widths; distinguish live range selection.

- [`vanbaalen2020bayesianbits`](../papers/2020-van-baalen-bayesian-bits.md): Learned residual precision gates and zero-bit pruning; distinguish power-of-two bit widths from binary scales.

- [`rouhani2023microexponents`](../papers/2023-rouhani-shared-microexponents.md): Hardware-selected two-level exponents and modified dot reductions; calibration-free casting already exists.

- [`amd2026twolevel`](../papers/2026-amd-quark-two-level.md): Documented live block/pair exponent selection and explicit metadata; software emulation is not native integer-array support.

- [`nvidia2026ptxreciprocal`](../papers/2026-nvidia-ptx-reciprocal.md): Explicit reciprocal rounding/FTZ contracts; virtual ISA operations do not establish native latency or energy.

- [`oh2026qflash`](../papers/2026-oh-qflash.md): Live scales and fused integer accumulation; granularity costs.

- [FPGA QFlash](../papers/2026-lou-qflash-fpga.md): prepared quantization and live softmax state in fused HLS engines; distinct from the GPU QFlash current-scale implementation.

- [MixQuant](../papers/2026-misra-mixquant.md): randomized upstream quantized contexts for offline sensitivity scoring; budget-adaptive allocation is distinct from calibration-free live activation control.

- [RoMeo](../papers/2026-zhang-romeo.md): rotations plus dynamic exceptional-token handling; abstract/artifact evidence, full method and hardware transfer costs pending.

- [Activation sensitivity framework](../papers/2026-xu-activation-sensitivity.md): gradient-weighted PTQ covariance and propagation analysis; abstract-level evidence, not a verified live hardware estimator.

- [SignRot](../papers/2026-gim-signrot.md): Prepared sign alignment plus asymmetric activation quantization; single-pass calibration and online sign-flip boundary.

- [VisionMX](../papers/2026-cohen-visionmx.md): Primary AAC calibration objective reviewed; prepared channel correction is distinct from dynamic block scales.

- [QuantDemoire](../papers/2025-chen-quantdemoire.md): Sampling-based activation ranges and frequency-aware image restoration calibration; revised2026 abstract checked.

- [ORQ-ViT](../papers/2025-he-orq-vit.md): ViT outlier decomposition and dequantization overhead; publisher excerpts/DOI metadata, full text pending.

- [DVD-Quant](../papers/2026-li-dvd-quant.md): Primary activation-scaling and bit-switching rules reviewed; implementation and hardware cost remain unverified.

- [HGA-Quant](../papers/2026-liu-hga-quant.md): Primary CAPS stage-plan construction and runtime switching reviewed; current-value-dependent planning is distinct.

- [Activation-density quantization](../papers/2021-vasquez-activation-density.md): Training-time density-guided precision/pruning and discrete PIM cost comparison; distinct from per-row inference decisions.

- [`urbinati2024sumtogether`](../papers/2024-urbinati-sum-together-design.md): Prepared precision and affine-correction hardware.

- [`hu2025signmagnitude`](../papers/2025-hu-sign-magnitude-dual-trees.md): SM/BLCS hardware; live selector unresolved.

- [`jiang2026collaborativekws`](../papers/2026-jiang-collaborative-kws-compression.md): Calibrated joint compression; FP16 deployment boundary.

- [`xie2025amove`](../papers/2025-xie-amove.md): Online cluster scales; coupled dequantization.

- [ALOHA-FP2I](../papers/2024-rathor-aloha-fp2i.md): Hardware rounding comparator; indexed excerpts only, without target-cycle or divider equivalence.

- [BSDiT](../papers/2026-wang-bsdit.md): Diffusion-specific rotation/quantization hardware comparator; screened abstract only, exact runtime policy unresolved.

- [AQuant CODEC](../papers/2026-song-aquant-codec.md): Exponent-similarity and delta-quantization hardware; screened abstract, full reconstruction/scheduling costs pending.

- [ATRQ](../papers/2025-cai-atrq.md): Embedded mixed-range records, split outlier PE and accumulator comparator; screened abstract, exact policy/format pending.

- [Kameleo](../papers/2026-geens-kameleo.md): Online workload-prefix precision selection; compare current-block adaptation, candidate-state costs and empirical quality guarantees.

- [BSViT accelerator](../papers/2024-wang-bsvit.md): Patch precision and dense/sparse bit-serial hardware; screened abstract, exact policy and code domains pending.

- [MHDiff](../papers/2025-qi-mhdiff.md): Spatial precision/packing and reconstruction traffic comparator; official description only, full method pending.

- [MoBiQuant](../papers/2026-wang-mobiquant.md): Learned runtime weight-slice routing; distinguish activation control, preparation and conditional residue guarantees.

- [CentriQ](../papers/2026-jovanovic-centriq.md): live mean/range estimation with original-weight rank-1 restoration.

- [TM-IQR](../papers/2022-el-kurdi-zero-shot-dynamic-quantization.md): live clipping with sorted token maxima; hardware observation costs remain explicit.

- [AQuant](../papers/2023-li-aquant.md): calibrated rounding borders evaluated on current activations; fused preparation remains a strong comparator.

- [SSDi8](../papers/2026-kim-ssdi8.md): persistent integer dataflow with prepared mean correction; online statistics and physical costs remain separate.

- [Token-Group Quantization](../papers/2026-chung-token-group-quantization.md): prepared routing comparator.

- [Fixed-point smoothing](../papers/2026-lam-fixed-point-smoothing.md): calibrated group interactions, distinct from live control.

- [Threshold compilation](../papers/2026-berganski-multithreshold-activation-compilation.md): prepared layer tails; online threshold updates remain separate.

- Complex-quantization comparator: [geng2026complexfield](../papers/2026-geng-complex-field-quantization.md) — Trained real/imaginary coupling and layer widths; indexed training/method sections, not autonomous current-group range selection.

- Complex-hardware comparator: [lee2023paq](../papers/2023-lee-polar-form-aware-quantization.md) — Polar-aware representation, accelerator support and complex-layer scheduling; institutional abstract only, detailed encoding/circuit unread.

- Further complex-hardware comparator: [lee2025cvmax](../papers/2025-lee-cvmax.md) — Polar shift quantization and dedicated acceleration; publisher abstract only, not a verified live Cartesian range controller.

## Precision gating comparison — 2026-12-08

[Precision Gating](../papers/2020-zhang-precision-gating.md) is a direct
comparator for bit decomposition and live refinement; learned gates differ from
calibration-free control. Retention and hardware scheduling require pricing.

Additional activity/approximation comparator: [On the impact of smart sensor approximations on the accuracy of machine learning tasks](../papers/2020-jahier-pagliari-sensor-approximation.md) — Approximate differential encoding and rounding for lower sensor-link activity; separate transmission from internal activation compute.
Additional comparator: [EFQ-Softmax](../papers/2026-han-efq-softmax.md) — Live exponent-only block scales with calibrated score-to-code thresholds; runtime scaling and offline parameter preparation coexist.
Additional comparator: [Information Limits and Output Geometry](../papers/2026-anonymous-attention-output-geometry.md) — Secondary-only report of joint value/probability constraints; live code generation and paid observation require separate mechanism comparisons.

- [WO2020135093A1](../papers/2020-yi-winograd-overflow-transform-scaling.md): primary Figure 2 checks current transformed-input overflow and jointly rescales input/weight transforms; finite exactness and prepared-weight costs remain distinct.

- [WO2024224534A1](../papers/2024-ntt-clipping-aware-winograd.md): primary Figure 8 uses measured clipping to change subsequent scales or disable Winograd, with explicit later-frame feedback and prepared thresholds.

- [PaYN accelerator](../papers/2026-jin-payn-accelerator.md): Calibrated live dispatch, Sobol pairing and paid array/repacking organization.

- [MixDiT](../papers/2025-kim-mixdit.md): Prepared mixed-MX allocation, channel reorder and precision-flexible systolic execution; simulator-based hardware comparison.

- [Ascend AdaLayerNormQuant](../papers/2026-ascend-adalayernorm-quant.md): Existing live row-range fusion; API phases do not specify data passes.

- [vLLM dynamic norm/quant source](../papers/2026-vllm-dynamic-norm-quant-source.md): Explicit RMS, live-scale and final-conversion loops, with intermediate-cast contracts.

- [Work In Progress: Linear Transformers for TinyML](../papers/2024-scherer-waveformer.md): Trained integer linear attention protects the denominator stabilizer; unchanged-checkpoint runtime adaptation is a different contract.

- [Ecco](../papers/2025-cheng-ecco.md): live activation codec and fixed-block metadata; prepared entropy patterns belong to its separate weight/KV path.

- [Energy-Efficient Visual Inspection with FFT-Based CNNs and Adaptive Floating-Point Quantization](../papers/2026-krupp-fft-cnn-fp8.md): Prepared FFT stage scaling and calibrated layer biases; current-block autonomous selection remains a separate question.

- [Stochastic Rounding Variance and Probabilistic Bounds: A New Approach](../papers/2023-el-arar-variance-sr.md): Variance-based SR bounds; operation-rounding and activation-rounding contracts differ.

- [Probabilistic error analysis of limited-precision stochastic rounding](../papers/2025-el-arar-limited-sr.md): Finite random bits introduce bias; probability guarantees retain implementation assumptions.

- [High-Rate Quantized Matrix Multiplication I](../papers/2026-ordentlich-high-rate-matmul.md): Generic quantized-MatMul rate/distortion; expected asymptotic bounds differ from live certificates.

Additional comparator: [SemanticDialect: Semantic-Aware Mixed-Format Quantization for Video Diffusion Transformers](../papers/2026-jang-semanticdialect.md) — Preserve the reviewed numerical, observation and implementation scope.

Additional comparator: [Arithmetic-information disclosure](../papers/2026-cn121523639-error-budget.md) — Distinguish available numerical metadata from a validated policy and complete hardware cost.

Representation-symmetry comparator: [GaugeQuant](../papers/2026-bento-gaugequant.md) learns rotations during training; full-precision invariance is distinct from quantized-family equivalence.

Quadratic-bound comparator: [CoS-VQ](../papers/2026-xu-cos-vq.md) uses residual-aware block majorization for prepared weight-code/scale optimization; a live observer needs a separate contract and cost analysis.

Representation comparator: [wang2020bitsplit](../papers/2020-wang-bit-split-ecaq.md) — prepared activation-scale folding and weight reconstruction.

Representation comparator: [li2026osaq](../papers/2026-li-osaq.md) — additive weight-range suppression under a second-order near-null model.

Representation comparator: [zhao2025q2n](../papers/2025-zhao-q2n.md) — approximate calibration-null projection and practical channel-scale fitting.

Representation comparator: [studer2014democratic](../papers/2014-studer-democratic-representations.md) — established range minimization within a linear-output equivalence class.

- [`wang2026arhq`](../papers/2026-wang-arhq.md): Compare prepared residual geometry with live observations and actual output quality; reading limits are in the canonical review.

- [`song2026kliquant`](../papers/2026-song-kli-quant.md): Compare prepared residual geometry with live observations and actual output quality; reading limits are in the canonical review.

- [Inner Product Aware Quantization](../papers/2026-white-inner-product-quantization.md): Directional-variance optimization; distinguish prepared codebooks, runtime activation decisions and realized-error contracts.

- [ResRound](../papers/2026-zhang-resround.md): Live selection and complete overflow correction; training-specific implementation.

- [`li2026mondeqquantization`](../papers/2026-li-mondeq-quantization.md): Both weight perturbations and per-iteration activation/arithmetic errors; adaptive precision is already discussed.

- [`wang2026fade`](../papers/2026-wang-fade.md): “Dynamic” correction is computed during calibrated weight quantization; inspect the decision phase before comparing runtime methods.

- [`equitz1991successive`](../papers/1991-equitz-successive-refinement.md): Established general apparatus; preserve its model assumptions before claiming a new unification.

Additional comparator: [nascimento2023hyperblock](../papers/2023-nascimento-hyperblock.md) — The primary author abstract proposes grouping exponents to reuse quantized tensors; full-text rounding and update contracts remain unchecked.

- [`chen2022convolutionbounds`](../papers/2022-chen-convolution-communication-bounds.md): Mixed-width convolution communication bounds and shared-input/separate-accumulator mapping already exist.

- [`agarwal2013mergeable`](../papers/2013-agarwal-mergeable-summaries.md): Summary mergeability needs a declared numerical query and acquisition contract.
## Signed scale and finite codebook comparator

[`sadi2024onlinefp8`](../papers/2024-sadi-online-fp8-bias.md): Separate hardware bias estimation from the semantics of a current-group safety query; the canonical review records timing and implementation scope.

[`colbert2026signedsymmetric`](../papers/2026-colbert-signed-symmetric.md): Polarity exploits the full signed alphabet's extra endpoint. Narrow symmetric activation codebooks and midpoint-sensitive decoder equivalence require separate contracts.

[`li2020scaleinvariantmrq`](../papers/2020-li-scale-invariant-mrq.md): Exact composition-compatible reconstruction and scale dependence are established multiresolution questions. Grid-distance inclusion alone does not establish independent RNE requantization.

- [`amboage2026piso`](../papers/2026-amboage-piso-scales.md): Code-transition sweeps and incremental calibrated objectives are established; offline weight-scale optimization differs from a paid online source/receiver certificate.

- [`kuzmin2022fp8exponent`](../papers/2022-kuzmin-fp8-exponent.md): FP8 grid/scale and expected-error analysis are prior; exact live merge and source-acquisition costs require their own evidence.

- [`dincic2025simplifiedfp`](../papers/2025-dincic-simplified-floating-evaluation.md): Gaussian SQNR approximation is existing compact error evaluation; abstract-only reading leaves detailed construction and exact empirical transfer unresolved.

- [`shen2024efficientfp8`](../papers/2024-shen-efficient-post-training-fp8.md): Static and dynamic FP8 scaling are existing baselines; selected-model gains coexist with a lower aggregate dynamic E4M3 pass rate.

- [`granlund1994invariantdivision`](../papers/1994-granlund-invariant-integer-division.md): Reciprocal multiplication for runtime-invariant divisors is prior; exact live-range casts still need bounded widths, correction and tie handling.

- [`randriambololona2014codepowers`](../papers/2014-randriambololona-code-powers.md): Product-closure and disjoint-support structure are prior; numerical source and action premises remain essential.

- [`fournarakis2021hindsight`](../papers/2021-fournarakis-in-hindsight.md): Producer-side statistics for next-iteration ranges are prior; retain the observation lag and initialization premise.
[SliceGPT](../papers/2024-ashkboos-slicegpt.md): Prepared graph rewrites are an existing control; current-input precision decisions and finite-arithmetic validity require separate analysis.
[Boolean-slice analysis](../papers/2016-filmus-boolean-slice.md): Finite residual constraints can change the relevant quality function; a uniform comparison law does not establish neural admission rates.
[Binary quadratic linearization](../papers/2021-hu-binary-quadratic-linearization.md): Constraint-dependent receiving-error simplification has prior mathematical machinery; actual quantizer support and live acquisition remain explicit premises.
[Layer normalization](../papers/2016-ba-layer-normalization.md): Separate ideal producer moments, finite stored outputs and the residual constraints preserved by the subsequent encoder.

- [`shlezinger2019hardwaretask`](../papers/2019-shlezinger-hardware-task-quantization.md): Existing task-sensitive representation design; retain the statistical, dither and implementation-cost assumptions.

- [`demir2021bussgang`](../papers/2021-demir-bussgang-decomposition.md): Exact linear projection is established; diagonal gain and independent distortion require separate premises.

- [`bernardo2023nonuniformtask`](../papers/2023-bernardo-nonuniform-task-quantizers.md): Existing Bussgang-based design; verify nonlinear cross-moment closure before transferring decorrelation claims.

- [`polyanskiy2016testing`](../papers/2016-polyanskiy-wu-hypothesis-testing.md): Source-side and code-only monitors have different observation experiments; samples, query cost and device cycles remain separate.

## Ordered rounding and a fixed receiving map

[Finite-frame sigma–delta](../papers/2006-benedetto-sigma-delta-frames.md)
gives the difference-of-columns and boundary-state formulation for first-order
feedback on a fixed receiving frame. The comparison depends on the order of the
receiving vectors. [Frame Quantization of Neural Networks](../papers/2025-czaja-frame-neural-quantization.md)
applies this idea to prepared weight and bias expansions. Together with
[Dither NN](../papers/2019-ando-dither-nn.md), these sources cover important
precedents on both the mathematical and neural implementation sides.
A live activation experiment using existing nonuniform hardware codebooks
must establish its feasible rounding choices and price both local feedback
state and any operand reordering.

## Several reductions reading the same codes

[Coordinate Attention](../papers/2021-hou-coordinate-attention.md)
provides a concrete graph with two directional reductions and a direct
path. [Two-dimensional sigma-delta quantization](../papers/2020-lyu-sigma-delta-images.md)
supplies a causal construction for the reductions.
[Two-way rounding](../papers/1995-knuth-two-way-rounding.md) gives an
offline comparison with different rounding constraints. The
[streaming state bound](../../notes/core/state-for-shared-reductions.tex)
asks how much memory any fixed production order requires when the same
codes must preserve several sums. Computing descriptors before the write
changes the interface and must be compared separately.

## What is dynamic when the weights are already quantized?

[Diffusers](../papers/2026-diffusers-activation-contracts.md) separates
the weight-only and joint paths down to the target linear module.
[TensorRT](../papers/2026-tensorrt-weight-activation-schemes.md)
documents different rules for INT4 and MXFP8.
[AWS Neuron](../papers/2026-aws-neuron-mx-pair.md) makes scale
generation an explicit vector instruction before a scaled tensor
operation. The three decisions are which reader may use a narrower
input, which range the current values require and where that work
runs. Only the second decision follows from a dynamic scale.

## When can the first group be finalized?

[Kang et al.](../papers/2026-kang-token-anchored-activations.md)
derive local integer factors from the maximum over a token. The
first group can have its own range ready while the final scale
remains unknown. Compare the information needed until the last
group arrives with the quality cost of an earlier commitment.
