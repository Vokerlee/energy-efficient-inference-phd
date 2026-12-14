# 07 — Joint activation quantization and structured sparsity

[SATIN](../papers/2026-lu-satin.md): Existing runtime coupling of precision, sparsity, fetching and ISA; distinguish calibrated first-order propagation from an all-input task certificate.

[D-Legion](../papers/2026-abdelmaksoud-d-legion.md) is a combined
precision/sparsity comparator; its zero-tile book is prepared offline.

[SGA-Sparse](../papers/2026-yin-sga-sparse.md) trains native routing with
weight quantization; equivalent traffic width differs from arithmetic width.

Gate-first comparator: [CATS](../papers/2024-lee-cats.md) uses calibrated
thresholds and a live gate mask to select subsequent projection weights.

Additional comparator: [PTX sparse MMA contract](../papers/2026-nvidia-sparse-mma-contract.md) — Legal 2:4 metadata and fragment packing do not establish numerical equivalence with a dense expansion.

Additional comparator: [Dissecting Tensor Cores](../papers/2022-sun-dissecting-tensor-cores.md) — Sparse/dense performance counterparts and numerical probes; zero removal still needs a finite-arithmetic contract.

Additional comparator: [cohen2015multiobjective](../papers/2015-cohen-multiobjective-sampling.md) — Known coordinated max-envelope sampling and ForEach/ForAll distinctions; sample size is not physical tile cost.

Additional comparator: [li2026certifiedsparse](../papers/2026-li-certified-sparse-attention.md) — Certified nested sampling already shares GQA scans; retained originals, scan floor and physical packing remain costs.

Additional comparator: [choi2018jointwinograd](../papers/2018-choi-joint-spatial-winograd.md) — One compressed model for spatial and Winograd deployment; joint regularization, codebook fine-tuning and domain-specific pruning are preparation costs.

Additional comparator: [Sparse quantization neural network coding mode identification method and system](../papers/2021-zhou-bit-bottleneck-patent.md) — Training-derived sparse bit coefficients with disclosed accelerator integration; distinguish prepared masks from live mode selection.

Reviewed: **2026-11-08**. Four additional focused paper notes and shared
systolic, feeder, outlier, and decomposition sources.

## What already exists

The combination is well researched at several levels:
[SPARQ](../papers/2021-shomron-sparsity-aware-quantization.md) exploits runtime
activation bit structure; [S2TA](../papers/2022-liu-s2ta.md) supports structured
activation sparsity; [Panacea](../papers/2025-kam-panacea.md) combines
representation choices with slice-level opportunities.
[SharQ](../papers/2026-meng-sharq.md) supplies an online sparse/dense low-bit
baseline. A contribution therefore needs a specific improvement, not the
generic combination of quantization and sparsity.

## Different kinds of sparsity

| Structure | What it might avoid | What it requires |
|---|---|---|
| Existing numerical zeros | Ineffectual operations | Detection and compatible skipping |
| Runtime forced N:M mask | Bounded work per group | Additional approximation and mask generation |
| Entire zero blocks/columns | Whole operations or deliveries | Suitable physical alignment |
| Bit/slice structure | Parts of arithmetic/representation | Specialized datapath and correction |
| Sparse exceptions or backbone | A selected computation path | Packing, metadata, and result combination |

[SCNN](../papers/2017-parashar-scnn.md) illustrates compressed execution,
while [Sparseloop](../papers/2022-wu-sparseloop.md) distinguishes format,
gating, and skipping costs. Percent zeros alone does not determine any of these
benefits.

## The quantization interaction

Quantization can map small values to represented zero, but the amount depends
on scale, rounding, and clipping. Masking can reduce the range of retained
values and improve their precision, while introducing a separate pruning error.

For asymmetric integer quantization, real zero is generally represented by
the zero-point code z. Testing only whether the stored integer equals zero
can therefore be incorrect. The hardware must match the numerical
representation and account for centering/correction.

Track the intermediate representations in this order: original activation,
mask/decomposition, quantized operands, and executed result. Count errors and
savings at the stage where they occur.

## Systolic mapping constraints

A regular N:M pattern can bound work, but support depends on which operand and
dimension the hardware compresses. Transposing/repacking an activation to fit
a weight-oriented sparse mode has costs and can change dataflow.

[Late IM2COL](../papers/2020-liu-sparse-systolic-tensor-array.md) and
[SPOTS](../papers/2022-soltaniyeh-spots.md) connect operand formation with sparse
execution. Deterministic padding, activation zeros, and artificial packing
zeros must remain separate.

A pattern usable in a flexible sparse engine may still map poorly to our
regular array. [Flexagon](../papers/2023-munoz-martinez-flexagon.md) is a
comparison for traversal/reduction choices, not a drop-in systolic mechanism.

## Candidate experiment matrix

Compare at fixed weights, quality target, and hardware resources:

1. dense BF16/reference execution;
2. dense low precision;
3. existing-zero handling without forced pruning;
4. structured activation masking at fixed precision;
5. joint masking and quantization;
6. a correction/decomposition path where supported.

Ablations should separate scale improvement from avoided work. Use measured
activation patterns, including non-ReLU and diffusion workloads; do not assume
their zeros resemble older CNNs.

Collect physical block occupancy, mask/scale/index bytes, compaction operations,
per-PE work imbalance, issued cycles, buffers, and final task quality. Include
dense fallback when preparation or sparse execution loses efficiency.

## Research direction and limits

A potentially useful investigation is a causal policy that selects dense versus
structured sparse execution and numerical precision under one bounded budget.
The reviewed work makes that a crowded comparison space; novelty remains
unestablished.

The [action-model approach](../papers/2022-wu-sparseloop.md) can support early
evaluation, but measured correlated patterns and a valid hardware contract are
required. No joint algorithm or energy result has been validated here.

## Sparse attention and activation sparsity

Supplement reviewed **2026-11-14** from original full texts. Attention sparsity
removes selected token interactions; it does not require Q, K, or V to contain
numerical zeros. Retained blocks can still use dense matrix multiplication.

| Method | Selection | Preparation and transfer limit |
|---|---|---|
| [STA](../papers/2025-zhang-sliding-tile-attention.md) | Spatial-temporal tile windows | Profiled per-head choices; optional fine-tuning is a separate variant |
| [SpargeAttention](../papers/2025-zhang-spargeattention.md) | Live block prediction plus a later softmax-aware filter | Quantized implementation already exists; charge preparation |
| [NSA](../papers/2025-yuan-native-sparse-attention.md) | Compressed context, selected blocks, local window | Native model training, not an interchangeable post-training baseline |
| [GSRS](../papers/2026-dai-growing-sparsity-reduced-search.md) | Step-dependent Top-p with candidate reuse | Early search and retained state; persistence is empirical |

The generic combination of quantization and sparse attention is established.
A proposed policy needs a more specific contribution and matched baselines.

For a systolic target, count **issued physical blocks** in both QK and PV,
including partial occupancy. A token mask may save no array work if every
physical block retains something. Include index generation, gather/reordering,
mask storage, selection latency, and any dense fallback.

A proposed ablation uses dense BF16, dense low precision, sparse BF16, and
sparse low precision under the same full-model quality requirement.
First freeze a common mask to isolate arithmetic error; then run the live
selector on the altered trajectory. Quantization can change rankings and
therefore the selected computation. Measure this interaction rather than
assuming the two approximations are independent.

## Diffusion accelerator comparisons

Supplement reviewed **2026-11-14** from original methods, with one explicit
full-text dependency.

| Source | Existing combination | Required comparison distinction |
|---|---|---|
| [Ditto](../papers/2025-kim-ditto.md) | Width classification and zero skipping on differences | History, encoder, reordering, reconstruction |
| [SQ-DM](../papers/2025-fan-sq-dm.md) | Prepared precision and live channel routing | ReLU replacement/fine-tuning versus unchanged checkpoint |
| [EXION](../papers/2025-heo-exion.md) | Output reuse/prediction and compaction | An omitted output is not a zero input |
| [Cambricon-D](../papers/2024-kong-cambricon-d.md) | Differential dataflow | Full-text details pending |

The generic idea of one hardware observation supporting precision and skipping
already has relevant prior art. Compare a specific new policy at matched
hardware resources and full-model quality. Include dense refresh and metadata;
do not credit checkpoint modifications to the runtime selector.

## Packing, compression, and actual skipped work

Supplement reviewed **2026-11-14**.

- [Column combining](../papers/2019-kung-column-combining.md) improves systolic occupancy through prepared weight packing and model changes.
- [Dual-side Sparse Tensor Core](../papers/2021-wang-dual-side-sparse-tensor-core.md) pairs sparse operands with bitmap lowering and outer-product execution.
- [Compressing DMA](../papers/2018-rhu-compressing-dma.md) reduces traffic on a particular transfer path, without by itself changing array cycles.

Keep these benefits separate in a runtime activation experiment. Account for
packing/index generation, order restoration, metadata, additional source reads,
and the supported sparse operand/dimension. A smaller stored tensor, fewer
useful MACs, and fewer issued physical blocks are three different observations.

Compare prepared weight mechanisms as baselines while keeping weights fixed
for the proposed activation-only policy. Do not silently charge their model
changes to one system and omit them from another.

## Search record

Web searches on **2026-11-08** covered post-training sparsity-aware
quantization, Panacea, SCNN, and Sparseloop, with reference chaining to the
already reviewed systolic and online-decomposition papers. Full-text focus:
representation, mask generation, accumulation, and cost boundaries.
The review is targeted and does not cover every structured-sparsity proposal.

## Runtime sparsity beyond numerical zeros

Supplement reviewed **2026-11-22**. Keep three opportunities distinct:
thresholding activations, omitting selected attention interactions, and reusing
prior outputs instead of recomputing them. Each changes a different computation.

[Activation Concentration](../papers/2026-yang-activation-concentration.md)
compares scalar and column inactivity under a particular FFN-Reuse mapping.
Its column constraint must not be generalized to every systolic design.
[Phantom](../papers/2026-fu-phantom.md) instead compacts selected temporal updates
into dense work; [DiSC](../papers/2026-yoon-disc.md) co-designs reuse and sparse
attention with bank distribution. Packing and memory scheduling are therefore
existing research mechanisms, not automatic novelty.

Joint precision/pruning also has specific comparators:
[APT](../papers/2026-yoo-apt.md) uses runtime attention masks with prepared
threshold statistics; [DSTAR](../papers/2026-zhang-dstar.md) combines live
differential precision with prepared attention masks and temporal reuse.
Neither can be classified as entirely offline or entirely preparation-free.

Measure avoided arithmetic switching, issued cycles and storage/transfer
changes separately. Gating need not reduce cycles; compaction can reduce work
but add selection, gathering and utilization costs. Report full-model quality,
including the changed diffusion trajectory. Percentage scalar sparsity alone
establishes none of these benefits.

## Concrete combined-method comparators

Supplement reviewed **2026-11-22** from the stated method sections.

| Method | Combination already present | Boundary to preserve |
|---|---|---|
| [DIP](../papers/2025-federici-dip.md) | Live pruning scores modified by cache residency | Flash/DRAM-limited decoding; optional adaptation |
| [Chipmunk](../papers/2025-silveria-chipmunk.md) | Shared token-chunk masks, temporal deltas, dense packing | Stored history; MLP selection includes a smaller matrix product |
| [RT-Lynx](../papers/2026-cong-rt-lynx.md) | N:M activation pruning, norm compensation, LoRA and fusion | Correction work and training are part of the complete method |
| [WiSparse](../papers/2026-chen-wisparse.md) | Live weight-aware masks and mixed sparsity allocation | Calibrated exponents/thresholds; mixed granularity means block/layer allocation |
| [Prox](../papers/2026-liu-prox.md) | Quantized proxy selection and sparse exact recomputation | Extra proxy products, stored weights and calibrated thresholds |

Do not equate training-free with calibration-free, or a shared mask across
projections with a shared mask across token rows. Neither the generic
combination nor memory awareness alone establishes novelty.

For interacting techniques, compare each alone, both application orders,
and a jointly selected version on the same supported hardware actions and
full-model quality targets. Include an optimized fixed combined policy.
This distinguishes a combination benefit from the benefit of one component,
extra preparation, correction work or an unsupported execution mode.

## Signed geometry and assignment comparisons

Supplement reviewed **2026-11-22**.

| Source | Existing mechanism | Scope distinction |
|---|---|---|
| [VR-SparseQuant](../papers/2026-khaki-vr-sparsequant.md) | Quantization-error gains select sparse contributions | Local reconstruction objective; prepared scale ratio |
| [WAS](../papers/2025-wang-was.md) | Receiving-weight norm scores activation importance | Prepared allocation and thresholds |
| [RoShift](../papers/2026-song-roshift.md) | Weight geometry informs activation sparsification | Prepared rotations and runtime corrections |
| [SparseSwaps](../papers/2025-zimmer-sparseswaps.md) | Gram-based quadratic mask refinement | Calibration inputs and prepared parameter masks |

Output-error objectives and pairwise quadratic interactions are established
mathematics. A bounded runtime activation mechanism still needs an exact
preparation/execution comparison; changing which operand is pruned is not a
novelty proof. A group-local objective also omits interactions between groups.

## Older mechanisms constrain broad combination claims

Supplement reviewed **2026-11-22**. [Sigma-Delta networks](../papers/2016-oconnor-sigma-delta.md)
already connect temporal differences, sparsity and quantized emissions.
[Adaptive Tiling](../papers/2018-kung-adaptive-tiling.md) connects prepared
sparsity to array invocation count. These sources do not close every live
activation case, but prevent claiming either generic combination as new.

## Prepared representations versus runtime hardware selection

The [FPGA co-design study](../papers/2025-hsieh-fpga-sparse-quantized.md) prepares
weights offline and executes dequantized floating-point values. Its hardware
zero handling is distinct from current-activation selection, low-bit storage
and native low-bit arithmetic. None implies all the others. Hardware novelty
must be evaluated at the actual decision and execution boundary.

## Zeros, compression and spare representation capacity

Supplement reviewed **2026-11-23**. [OverQ](../papers/2021-zhao-overq.md) already
uses zero slots for greater activation range/precision. [CompAct](../papers/2019-zhang-compact.md)
compresses activation storage but reconstructs a dense array stream. Compare
both with [SPOTS](../papers/2022-soltaniyeh-spots.md), which exploits zero-block
structure before GEMM. These mechanisms save different actions. Padding
coordinates, data zeros, quantized zeros and empty physical lanes must not be
combined into one sparsity statistic.

## Runtime bit sparsity and error-feedback trade-offs

Supplement reviewed **2026-11-23**. [BFP-CIM](../papers/2024-chang-bfp-cim.md)
already couples quantization with exponent/bit-level scheduling. Its analog
conversion costs cannot be transferred to a digital array. The spatial
feedback in [Dither NN](../papers/2019-ando-dither-nn.md) also changes activation
patterns. Count the resulting zeros and state accesses when comparing a new
rounding rule; reducing an error statistic is not a sparse-execution saving.

## Sparsity inside an activation code

Focused supplement **2026-11-24**. [SPARQLe](../papers/2026-parvathy-sparqle.md)
stores dense low bits and sparse high bits with a precision bitmap, and adds
selective weight-informed clipping. [SPARQ](../papers/2021-shomron-sparsity-aware-quantization.md)
already selects bit windows and shares paired zero-slot budgets. A smaller
bit count is not automatically fewer issued matrix operations; count the
representation, detector, bitmap, correction path and actual scheduling.

## Transform-domain sparse execution

Focused review **2026-11-24**: [WINS](../papers/2025-park-wins.md) already
co-designs structured transformed weights with sub-GEMM workload balance.
[Winograd-ReLU](../papers/2018-liu-sparse-winograd.md) already produces dynamic
transformed activation zeros, but changes network semantics and retrains.
Neither observation makes arbitrary live pruning of an unchanged model safe.
Compare useful products, padded array work, metadata and scheduling separately.

## Upsampling structure and quantized transform hardware

Reviewed **2026-11-24**: [Wino-transCONV](../papers/2020-di-winograd-transposed.md)
already combines structural-zero elimination, transforms and FPGA buffering.
[Quantized super-resolution hardware](../papers/2023-shi-quantized-winograd-sr.md)
explicitly combines upsampling, Winograd and quantization (abstract-only scope).
[Multi-FPGA3D mapping](../papers/2026-cao-multi-fpga-3d.md) adds a recent
structural-sparsity comparator at abstract/indexed-excerpt scope. Distinguish
zero insertion from repeated nearest-neighbor values, and prepared transforms
from actual current-input decisions; broad scope does not settle every such
case. Neither unavailable code nor an unread full method establishes novelty.

## Existing joint Winograd pruning and precision

Screened **2026-12-01**, publisher abstract only.
[BISWSRBS](../papers/2021-yang-biswsrbs.md) combines trained sub-row-balanced
Winograd weight sparsity, layer mixed precision and FPGA execution. Generic
combination is existing work. Transient source-dependent transform zeros or
range exceptions require a more specific comparison and full-text follow-up.


## Sparse Winograd Convolutional neural networks on small-scale systolic arrays — 2026-12-02

[Canonical review](../papers/2018-shi-sparse-small-systolic-winograd.md). Sparse Winograd, recursive memory layout and small-array co-design; fixed-model FPGA scope. Separate the inspected mechanism, original evaluation scope and any proposed transfer to another datapath.


## MaskPE: One Mask, Two Roles: Weight Placement and MAC Gating in Systolic Arrays — 2026-12-02

[Canonical review](../papers/2026-shih-maskpe.md). Position-preserving compressed weights and shared bitmap gating with RTL and bounded energy scope. Separate the inspected mechanism, original evaluation scope and any proposed transfer to another datapath.


## Matched pruning/quantization comparison — 2026-12-04

[Kuzmin et al.](../papers/2023-kuzmin-pruning-vs-quantization.md): see the canonical review for the error/compression comparison and limits of transferring weight results to live activation control.

- [`qin2025lowrankwinograd`](../papers/2025-qin-low-rank-winograd-3d.md): Final2025letter plus supplement combine trained low-rank3D Winograd updates, coordinate-column sparsity and compact ARM inference. Do not equate arithmetic-reduction ratios with hardware cycles.

- [`seo2024versa`](../papers/2024-seo-versa.md): Intermediate output paths and buffered subarrays support sparse/dense execution, with condensed weights and software output restoration. Charge preparation, buffering and partial accumulation.

## Bounded scheduling and activation precision

Supplement reviewed **2026-12-04**. [Bit-Tactical](../papers/2018-delmas-bit-tactical.md)
already combines bounded weight movement with live activation precision or
bit sparsity. Its lookahead/precision tradeoff is a useful comparator; generic
combination and bounded buffering are not sufficient novelty claims.

[SparseCol](../papers/2026-shi-sparsecol.md) supplies a fabricated comparator
for structured weight-bit sparsity, configurable dataflow and memory layout.
Its dense dynamic-attention path and prepared Bit-Flip weights must be separated
from live activation statistics; BTOPS/W uses bit-normalized operations.

[WCC](../papers/2022-finder-wavelet-compression.md) already combines Haar,
input-dependent joint shrinkage and quantization for pointwise convolutions.
Spatial row reduction must be compared with its shared-channel selection and
inverse costs, rather than presented as a new commutation identity.

[hotfilter2023sparseblox](../papers/2023-hotfilter-sparse-blox.md): Prepared thresholds, live block pruning and sparse-address cache at the producer. Reading scope and limits are in the canonical review.

[tai2023jointactivation](../papers/2023-tai-joint-activation-compression.md): Joint activation dimension/precision search; dynamic branches change during training. Reading scope and limits are in the canonical review.

[Input-dependent IDWT1998](../papers/1998-fernandez-input-dependent-idwt.md): inverse zero skipping is established; bitmap, buffering and output service remain costs.

[gao2023dpacs](../papers/2023-gao-dpacs.md): Hardware-aware live pruning and sparse dataflow; abstract-level review, not a cheap-controller implementation proof. Access and transfer limits are in the canonical review.

[buratti2026trewa](../papers/2026-buratti-trewa.md): Live attention-entropy-guided wavelet token reduction; distinguish batch-dependent policy from local matrix-input coding. Access and transfer limits are in the canonical review.

[yang2019dasnet](../papers/2019-yang-dasnet.md): Energy-ranked live activation masks and quantized deployment are existing mechanisms; rate preparation, finetuning, matrix-axis and ranking costs remain explicit.

[Rethinking Asymmetric Quantization: Hidden Symmetry in Vision Model Weights](../papers/2026-mori-dasq.md): Dense/additive sparse weight quantization and FPGA evaluation are existing; distinguish prepared outliers from live source routing. Reading scope and limits are in the canonical review (2026-12-05).

[Bell–Garland sparse vector kernels](../papers/2008-bell-garland-spmv.md): ELL/HYB padding and gather costs are established; transfer limits are explicit (2026-12-05).

Additional comparator: [ISTS](../papers/2026-wang-ists.md).

[Sparse/outlier hardware disclosure](../papers/2024-shafiee-sparse-outlier-hardware-disclosure.md) already combines activation outliers and structured weight sparsity. That combination alone is not a new contribution.

- Reviewed 2026-12-06: [`yuan2026sparsewinograd`](../papers/2026-yuan-sparse-winograd-fpga.md). Public sparse matching/scoreboard algorithms; full text and precision controller unread.

- [`vanbaalen2020bayesianbits`](../papers/2020-van-baalen-bayesian-bits.md): Learned residual precision gates and zero-bit pruning; distinguish power-of-two bit widths from binary scales.

- [Activation-density quantization](../papers/2021-vasquez-activation-density.md): Training-time density-guided precision/pruning and discrete PIM cost comparison; distinct from per-row inference decisions.

- [`hu2025signmagnitude`](../papers/2025-hu-sign-magnitude-dual-trees.md): SM/BLCS hardware; live selector unresolved.

- [Deltoris](../papers/2026-liu-deltoris.md): Temporal bit-sparse execution with cached-state and verification traffic; operator semantics and memory costs remain explicit.

- [BSViT accelerator](../papers/2024-wang-bsvit.md): Patch precision and dense/sparse bit-serial hardware; screened abstract, exact policy and code domains pending.

- [MCBP](../papers/2025-wang-mcbp.md): CAM pattern matching, shared intermediate sums and execution-aligned compressed storage are established hardware mechanisms; group and reconstruction costs remain explicit.

- [CoDR](../papers/2021-khadem-codr.md): combined weight reuse with stationary inputs/outputs; prepared encoding and metadata costs distinguish it from live activation-range control.

- Reviewed2026-12-07: [park2020winogradzeroskip](../papers/2020-park-winograd-zero-skip-disclosure.md): Winograd zero-density control with explicit accumulator-write costs.

- Reviewed2026-12-07: [zhang2020multimodeconv](../papers/2020-zhang-multimode-convolution-disclosure.md): Producer-side statistics select sparse direct convolution or Winograd.

- Reviewed2026-12-07: [wang2026spqt](../papers/2026-wang-spqt.md): SpQt jointly changes quantized layout, sparse GEMV and producer detection.

- [SSDi8](../papers/2026-kim-ssdi8.md): persistent integer dataflow with prepared mean correction; online statistics and physical costs remain separate.

- Additional repetition comparator: [hegde2018ucnn](../papers/2018-hegde-ucnn.md) — Repeated-weight factorization, prepared indirection and paid dataflow/width costs; focused primary reading.

- Additional repetition comparator: [park2022rare](../papers/2022-park-rare-computing.md) — Live activation/weight repetition detection; institutional abstract and metadata, full mechanism unread.

- Additional repetition comparator: [medina2025sirena](../papers/2025-medina-sirena.md) — Nibble-level repetition and sparsity hardware; publisher abstract/snippets, full implementation unread.

- Gating baseline clarification: [langhammer2024gateswitching](../papers/2024-langhammer-sparse-gate-switching.md) discloses held multiplier inputs during zero bypass and delayed pipeline control; count retained operands and accumulation separately.

- [Frequency-Domain Dynamic Pruning for Convolutional Neural Networks](../papers/2018-liu-frequency-dynamic-pruning.md): DCT patch/kernel basis and training-time reversible spectral masks; distinguish inference-time activation decisions.

- [ResRound](../papers/2026-zhang-resround.md): Live selection and complete overflow correction; training-specific implementation.

- [ribar2024sparqattention](../papers/2024-ribar-sparq-attention.md): Missing attention mass is already reassigned to a maintained mean; estimated selection differs from a certificate.

- [`tapson2026decodelate`](../papers/2026-tapson-decode-late.md): Code-bin activation accumulation delays decoding; count storage, grouping and actual floating reduction order.

- [`tropp2004greedisgood`](../papers/2004-tropp-cumulative-coherence.md): Existing cumulative correlation profiles quantify support interactions; source resolution, rounding and preparation costs remain distinct obligations.
