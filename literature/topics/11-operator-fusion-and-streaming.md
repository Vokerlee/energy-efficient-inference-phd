# 11 — Operator fusion and streaming inference

[Global context](../papers/2019-cao-global-context.md)
has a shared producer for spatial scores and values.
[The additive timm graph](../papers/2026-timm-gcresnet-context.md)
also includes channel mixing, normalization, activation and the
final residual before its output can be observed.

[Ring Attention](../papers/2023-liu-ring-attention.md) circulates paired data.
[Streaming attention](../papers/2026-chen-tight-streaming-attention.md)
and [cache I/O](../papers/2024-saha-attention-io.md) use different
information and output contracts. For a graph split across sites,
compare [Abelson](../papers/1980-abelson-information-transfer.md),
[Luo and Tsitsiklis](../papers/1993-luo-distributed-algebra.md)
and [algebraic communication](../papers/2026-blanc-algebraic-communication.md)
before attributing any result to derivative rank. An
[oscillatory operator bound](../papers/2002-wolff-oscillatory-operators.md)
can instead constrain the size of a successful binary transcript class.

For a uniform error contract, distinguish
[covering a parameter set](../papers/2006-pila-definable-parametrization.md)
from the [dimension in a different metric](../papers/2015-marikova-definable-metrics.md).
The responses to every legal future input determine the metric.

[Tree aggregation](../papers/2010-appuswamy-tree-computation.md)
combines exact response classes. Check
[the cut correction](../papers/2017-huang-cut-correction.md)
before transferring this argument to a different topology.

[Forney](../papers/2010-forney-shortest-basis.md) gives the minimal realization comparison. Count active generators and the old words read to update them separately.

[Crama and Gultekin](../papers/2010-crama-flexible-flowshops.md) study throughput with flexible operations on two machines and several intermediate-buffer assumptions. Compare the time when the legal assignment becomes known.

[`lemire2006extrema`](../papers/2006-lemire-running-extrema.md): Monotone queues provide an established streaming control; candidate retention and update bursts remain explicit resources.

[`harinarayan1996cubes`](../papers/1996-harinarayan-materialized-cubes.md): Existing materialized-view selection is a baseline for retaining reusable observations; the canonical review records abstract-only reading limits.

[Runtime inspector/executor](../papers/1993-leung-runtime-inspector.md): Separating plan metadata from operands is established; numerical source/view validity and acquisition/fusion costs require their own construction.

[Finite-horizon observability](../papers/2026-he-finite-horizon-observability.md): Physical continuation budgets and positive mass retention already have a mathematical apparatus; distinguish retained state from query/update service.

Additional comparator: [SmoothQuant shared-input source](../papers/2024-smoothquant-shared-input-source.md) — QKV, gate/up and parallel attention/FFN call sites already share preparation across receiving operators.

Additional comparator: [Model Optimizer source](../papers/2026-nvidia-shared-input-quantization-source.md) — Shared-input discovery, diffusion QKV grouping and prescale preparation are existing fusion mechanisms.

Additional comparator: [Lynx transfer](../papers/2026-han-lynx-progressive-transfer.md) — Progressive availability overlaps transfer with speculative computation and paid verification.

Additional comparator: [DualQuant](../papers/2026-salmani-dualquant.md) — Independent per-layer rescaling can limit shared activation-code reuse.

Additional comparator: [Finite attention responses](../papers/2026-huang-finite-attention-responses.md) — Sparse score edits can be evaluated through cached readout state without a full response recomputation.

Additional comparator: [Online softmax](../papers/2018-milakov-online-softmax.md) — Compact normalization state and rescaled partial-state merging are established.

Additional comparator: [HAC](../papers/2026-ichikawa-headwise-attention-correction.md) — Diagonal score updates have measured implementation overhead.

Additional comparator: [Mamba-2 / SSD](../papers/2024-dao-mamba2-ssd.md) — Parallel parameter projections and chunked execution have distinct scheduling and normalization dependencies.

Additional comparator: [ren2026converttwice](../papers/2026-ren-persistent-ozaki-chains.md) — Persistent residue chains with prepared drop planning; base extension restores range, not lost precision.

Additional comparator: [pan2026leapquant](../papers/2026-pan-leapquant.md) — Calibration-free boundary quantization, buffered updates and compensator tokens; charge window storage.

Additional comparator: [ViM-Q](../papers/2026-lyu-vim-q.md) — Tiled quantizer/LUT/postprocessing pipeline; finite buffering and rate matching need separate accounting.

Additional comparator: [Li et al.](../papers/2025-li-unified-input-winograd.md) — Transform-stage pipelining; distinguish network-operator fusion.

Additional comparator: [QuaRot](../papers/2024-ashkboos-quarot.md) — Check the transform axis, affine parameters and physical cost of the unfused operations.

Additional comparator: [foreland2026streamattention](../papers/2026-foreland-streamattention.md) — Author-listed systolic attention workshop comparator; full method inaccessible and unread.

Additional comparator: [anonymous2026attentionsigmadelta](../papers/2026-anonymous-attention-sigma-delta.md) — Disclosure abstract: fixed-scale tile quantization and tile-shaped error feedback; proof unread.

Additional comparator: [zhang2025sageattention2](../papers/2025-zhang-sageattention2.md) — Runtime INT4/FP8 attention, instruction-layout quantization and separate FP32 accumulation.

Additional comparator: [SystolicAttention](../papers/2025-lin-systolicattention.md) — Fused array-native attention avoids matrix/vector exchanges; its RTL, synthesis and CUDA numerical checks have distinct scopes.

Additional comparator: [Multi-Level Packing](../papers/2023-zhao-multilevel-packing.md) — Array/head packing and memory-constrained stage partition are established hardware techniques.

Additional comparator: [Bélády replacement analysis](../papers/1966-belady-replacement.md) — Known future-reference bounds strengthen fixed-loop operand-residency baselines.

Additional comparator: [Linearly Compressed Pages](../papers/2013-pekhimenko-lcp.md) — Fixed slots, exception pools, cached metadata and overflow handling are established memory-system mechanisms.

Additional comparator: [ZFPe](../papers/2022-lim-zfpe.md) — FPGA activation compression and burst arbitration.

Additional comparator: [AWS Neuron: fused AdaLN, gated residual and FP8 quantization](../papers/2026-aws-adaln-quant.md) — Trainium fused gated residual/norm and live row FP8 packing; separate BF16 residual and explicit scale tail.

Additional comparator: [6Bit-Diffusion](../papers/2026-su-sixbit-diffusion.md) — Calibrated previous-block-change predictor, live NVFP4/INT8 routing, outlier refresh and residual caching.

Reviewed: **2026-11-08**. Five new focused papers, with shared decomposition
and feeder references. Systolic execution remains the target.

## Why this matters even for compute-intensive inference

Removing intermediate transfers can reduce energy while an arithmetic path
remains the latency bottleneck. Fusion also changes the values and statistics
available to a quantizer and may remove the opportunity to inspect a complete
tensor.

[Hardware layer fusion](../papers/2016-alwani-fused-layer-cnn.md) and
[FlashAttention](../papers/2022-dao-flashattention.md) establish existing
approaches. [FuseMax](../papers/2024-nayak-fusemax.md) supplies a spatial
accelerator perspective beyond GPU kernels.

## Three different changes

| Change | Intended benefit | Required accounting |
|---|---|---|
| Keep intermediates local | Avoid transfers/materialization | Live storage, banking, halos |
| Overlap producer and consumer | Hide otherwise idle time | Dependencies, queues, stalls |
| Combine numerical transforms | Avoid repeated reads/conversions | Scale availability and rounding |

These mechanisms can coexist but must be evaluated separately.
[FlashAttention-3](../papers/2024-shah-flashattention-3.md) illustrates their
interaction; [FlashAttention-4](../papers/2026-zadouri-flashattention-4.md)
shows how changing hardware throughput moves the limiting stage.

## Attention as a bounded-storage example

QK products, normalization, and multiplication by V cannot be treated as one
unbounded matrix operation. A streaming implementation maintains normalization
state while visiting tiles and produces a numerically defined output.

Distinguish exact algebraic attention from approximated attention patterns,
and distinguish both from floating-point reordering. Lower precision adds
another approximation that needs full-model validation.

The execution model must include non-matrix work: exponentials, reductions,
normalization, elementwise operations, and transfers. Faster matrix multiplication
does not automatically accelerate these stages.

## Quantization creates new dependencies

If a producer emits values directly to a consumer, a scale based on the complete
consumer group may not yet be available. Compare:

- buffering/replaying that group;
- a causal historical or producer-derived scale;
- smaller groups with additional metadata;
- retaining higher precision across the fused boundary.

Fusing amax calculation into production does not mean the final amax is known
before earlier values must be quantized. Record decision timing explicitly.

Similarly, fusing two branches may reduce duplicated activation reads without
removing their arithmetic or combination cost.
[SVDQuant](../papers/2025-li-svdquant.md) provides a concrete execution baseline.
[Streaming im2col](../papers/2023-fornt-on-the-fly-im2col.md) is another producer
that can change statistics and reuse opportunities.

## A suitable experiment

Begin with one common operator chain or attention block:

1. define an unfused numerical reference;
2. add a storage-bounded fused schedule without approximation;
3. verify outputs under the declared arithmetic semantics;
4. introduce quantization at one explicit boundary;
5. measure complete-network quality and account for all stages.

Compare peak live storage, bytes at every boundary, issued work, nonlinear
actions, synchronization, latency, and energy estimates. Ensure the baseline
has the same memory capacity and reasonable fusion opportunities.

This is a proposed evaluation sequence, not an implementation task.

## Sparse attention within tiled execution

Supplement reviewed **2026-11-14**. Sparse attention chooses interactions to
retain; FlashAttention-style tiling and online normalization organize execution.
The two can coexist. Dense attention remains a useful reference for measuring
the approximation introduced by interaction removal.

[STA](../papers/2025-zhang-sliding-tile-attention.md) keeps dense work inside
selected tiles. [SpargeAttention](../papers/2025-zhang-spargeattention.md)
distinguishes skipping QK and PV together from skipping PV only after scores
have been computed. The second decision cannot retroactively save QK.

[NSA](../papers/2025-yuan-native-sparse-attention.md) is a separate trained
architecture comparison. [GSRS](../papers/2026-dai-growing-sparsity-reduced-search.md)
provides a temporal-search baseline: exact current block importance is recovered
after row normalization completes. This is not a statistic available for free
before the score computation that produced it.

Record whether blocks are excluded before normalization or contributions are
omitted later; preserve each method's denominator and output-update semantics.
Also record initialization, empty-row handling, and rescaling when the running
maximum changes. A correct mask alone does not define correct streaming output.

For portable experiments, first implement a fixed block mask with explicit
normalization semantics and full-forward evaluation. Next add one causal
selector, with its search passes and state charged. Finally vary retained-block
precision. Compare whole-model quality, QK/PV blocks, softmax work, live storage,
traffic, latency, and modeled energy. GPU results motivate candidates; they do
not validate a new systolic implementation.

This supplement is targeted, not an exhaustive sparse-attention survey.

## Framework integration and operator coverage

Supplement reviewed **2026-11-15**. [PyTorch custom-operator/export documentation](../papers/2026-pytorch-custom-cuda-operators.md)
provides integration and graph-inspection mechanisms. Module replacement alone
need not expose functional or fused products. Numerical behavior and the
coverage of the selected operator path require explicit verification.

## Search and limits

Web searches on **2026-11-08** covered fused-layer CNN accelerators,
FlashAttention, FlashAttention-3/4, and FuseMax. Full-text focus: dependencies,
local storage, non-matrix work, and numerical boundaries.

[Hardware-Aware FP4 FlashAttention-4](https://arxiv.org/abs/2609.04105) and
[recent block-scaled implementation work](https://pytorch.org/blog/low-precision-flash-attention-4-end-to-end-block-scaled-attention-for-blackwell/)
were screened as follow-up leads; their detailed results were not incorporated.

This is a targeted review, not a complete fusion-compiler survey. No new fusion
schedule or energy benefit is validated.

## Fused sparse preparation is an existing comparator

Supplement reviewed **2026-11-22**. [RT-Lynx](../papers/2026-cong-rt-lynx.md)
fuses online selection/compression and integrates a correction path.
Fusion itself is not a new contribution; compare required reads, retained
state and synchronization with an equally optimized combined baseline.

## Shared weights do not eliminate a second sparse product

Supplement reviewed **2026-11-22**. [VR-SparseQuant](../papers/2026-khaki-vr-sparsequant.md)
shares staged weights and an accumulator between two sparse streams. Its two
products retain dense nonzero work together; distinguish avoided duplicate
loads from removed arithmetic and include sparse metadata.

## Choose the correct range-observation baseline

Supplement reviewed **2026-11-22**. [Delayed-scaling documentation](../papers/2026-nvidia-delayed-scaling.md)
compares tensor scans. For producer-side groups, first determine whether values
can remain in local registers through current-maximum reduction and casting.
Avoiding a scan that this fused baseline never performs is not a saving.

## Upsampling without explicit expanded tensors

Supplement reviewed **2026-11-23**. [Colbert et al.](../papers/2021-colbert-upsampling.md)
already fold nearest-neighbor duplication into prepared weights, reducing2x
resize-plus3x3 arithmetic to4/9 of its original dense MAC count. This is a
baseline, not a new decomposition. [Sestito et al.](../papers/2021-sestito-flexible-convolution.md)
provide a distinct online remapping implementation for zero-insertion transposed
convolution. Check border/phase ordering, numerical formats, array utilization,
weight growth and buffering; modeled energy is not target-chip measurement.

## Existing Winograd fusion boundaries

[Tap-wise hardware](../papers/2022-andri-tap-wise-winograd.md) and
[spatial partial-output accumulation](../papers/2020-hattink-winograd-memories.md)
are established baselines. Compare storage and arithmetic together when moving
an inverse transform across a reduction. Reviewed **2026-11-24**.

[Winograd tile fusion](../papers/2021-ji-winograd-tile-fusion.md) supplies an
additional selection comparator at explicitly limited reading scope. Reviewed
**2026-11-24**; do not infer exact live-buffer behavior from its abstract.

## Streaming video architecture as an alternative

Reviewed **2026-12-01**. [LiveVAE](../papers/2026-an-livevae.md) replaces
convolutions through distillation, then combines bounded causal-window caches,
fusion, static-region compilation and selective FFN FP8 QAT. This is a
training-dependent alternative, not a measured energy baseline for unchanged
integer convolutions. Keep encoder and decoder scope explicit.
## Fixed conditioning versus approximate feature caching

[Diffusers caching documentation](../papers/2026-huggingface-diffusion-caching.md)
separates fixed text K/V reuse from approximate attention/block reuse.
Limited-cache precision, branch ownership and replacement costs require
separate analysis; precomputation itself is an existing baseline.


## Real-time decoder baseline

Reviewed **2026-12-01**. An [author decoder optimization report](../papers/2026-reactor-wan-decoder.md) combines layout, copy elimination and temporal batching. Compare a workload's actual decoder share and numerical reference; GPU timings are not accelerator energy.

## Concrete causal cache ownership

Reviewed **2026-12-01**. The pinned [NVIDIA Cosmos implementation](../papers/2026-nvidia-cosmos-wan-cache.md) exposes clone ownership, two-frame history and first-chunk behavior. Cache reuse itself is an existing baseline.

## Fused input and cache assembly baseline

Reviewed **2026-12-01**. The [vLLM-Omni fast paths](../papers/2026-vllm-wan-vae-fastpath.md) already combine normalization, causal assembly and cache refresh. Compare source compression with these fused paths rather than only an unfused graph.

## Folded video-decoder history

Reviewed **2026-12-01**. [LightVAE: Towards Compact and Efficient Video Autoencoders](../papers/2026-gu-lightvae.md): LightVAE is a prepared projected-history and weight-folding comparator.

## Denoiser cache versus convolution history

Reviewed **2026-12-01**. [LRQ-Cache: Compressing Feature Caches in Video Diffusion via Low-Rank Approximation and Quantization](../papers/2026-yao-lrq-cache.md): LRQ-Cache concerns step-wise denoiser caches, a different lifetime.

## Combined denoiser caching and precision

Reviewed **2026-12-01**. [QuantCache: Adaptive Importance-Guided Quantization with Hierarchical Latent and Layer Caching for Video Generation](../papers/2025-wu-quantcache.md): QuantCache already combines caching, precision and redundancy handling.

## Long-history KV state

Reviewed **2026-12-01**. [Quant VideoGen: Auto-Regressive Long Video Generation via 2-Bit KV-Cache Quantization](../papers/2026-xi-quant-videogen.md): Quant VideoGen concerns autoregressive attention history, not VAE stencils.

Reviewed **2026-12-01**. [CacheQuant: Comprehensively Accelerated Diffusion Models](../papers/2025-liu-cachequant.md): Joint caching/quantization error optimization precedes a new controller. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-01**. [Q&C: When Quantization Meets Cache in Efficient Image Generation](../papers/2025-ding-quantization-meets-cache.md): Cache/quantization variance compensation already has calibrated baselines. Reading scope and limits are stated in the canonical review.

## Symbolic transform implementation baseline

[Mazaheri et al.](../papers/2020-mazaheri-symbolic-winograd.md) establish symbolic recipes and CSE; charge storage and changed rounding explicitly.

- [`shen2026wavefront`](../papers/2026-shen-wavefront-datapath.md): Bank/byte addressing, padding validity and locally reconstructed overlap streams; RTL/FPGA scope.


## Approximate normalization providers — 2026-12-03

[Kang and Wang (2026)](../papers/2026-kang-softmax-rmsnorm.md): see the canonical review.

- [SplitZip: Ultra Fast Lossless KV Compression for Disaggregated LLM Serving](../papers/2026-guo-splitzip.md): see the canonical review and its comparison limits (reviewed2026-12-04).

- [PlaneZip: Lossless Bit-Plane Compression of Training Activations Offloaded over PCIe](../papers/2026-gu-planezip.md): see the canonical review and its comparison limits (reviewed2026-12-04).

- [Base-Delta-Immediate compression](../papers/2012-pekhimenko-bdi.md): base-relative coding and reconstruction latency are established; see the canonical review (2026-12-04).

[WACT](../papers/2026-lee-wact.md): see the canonical review for calibration, runtime guard and evaluation boundaries.

[ComPIM](../papers/2026-lee-compim.md): see the canonical review for compressed-domain placement and reader limits.

[ActNN](../papers/2021-chen-actnn.md): see the canonical review for runtime allocation, activation lifetime and training-versus-inference limits.

- Refreshed 2026-12-04: [NVDLA CMAC/CACC](../papers/2026-nvidia-nvdla-winograd.md) places Winograd inverse post-additions before buffered accumulation. Assembly-SRAM feedback, prefetch and backpressure are strong output-lifetime baselines; not every coordinate requires a separate spill.

[krishna2026zerodspwavelet](../papers/2026-krishna-zero-dsp-wavelet.md): Multiplier-free LL frontend; same-flow AvgPool and arithmetic replay expose transfer limits. Reading scope and limits are in the canonical review.

[Input-dependent IDWT1998](../papers/1998-fernandez-input-dependent-idwt.md): inverse zero skipping is established; bitmap, buffering and output service remain costs.

[shi2026hatq](../papers/2026-shi-hatq.md): Folded transform normalization; distinguish live PTQ ranges, prepared strategies and deployment overhead.

[marchand2001haarhardware](../papers/2001-marchand-haar-hardware.md): Pipelined Haar cells and cheap dyadic normalization are established technical mechanisms.

[gao2023dpacs](../papers/2023-gao-dpacs.md): Hardware-aware live pruning and sparse dataflow; abstract-level review, not a cheap-controller implementation proof. Access and transfer limits are in the canonical review.

[urban2026approximatehaar](../papers/2026-urban-approximate-haar.md): Approximate-add/subtract Haar hardware; public abstract/intro scope, no transferred quality or energy numbers. Access and transfer limits are in the canonical review.

[wang2026mfsa](../papers/2026-wang-mfsa.md): Shared multi-format dot-product PEs and live block-scale rebasing; separate arithmetic support from autonomous statistics/policy. Scope/assumptions are in the canonical review.

[solimine2026precisionmemory](../papers/2026-solimine-precision-memory.md): Precision-dependent bandwidth, packing and SRAM skew layout can change the ranking of compute-array architectures. Scope/assumptions are in the canonical review.

[StyleGAN2](../papers/2020-karras-stylegan2.md): Moving input-dependent channel gains between activations and weights is established and implemented; current integer weight recoding, context reuse and programming require a separate comparison (reviewed2026-12-04).

[FlashNorm: Fast Normalization for Transformers](../papers/2024-graef-flashnorm.md): Known norm-weight folding, deferred row scaling and bias/centering handling; distinguish finite-precision and graph eligibility. Reading scope and limits are in the canonical review (2026-12-04).

[Application Aware Tuning of Reconfigurable Multi-Layer Perceptron Architectures](../papers/2018-sanaullah-mlp-tuning.md): Existing streaming maximum search, deferred requantization and coupled buffer/interface costs. Reading scope and transfer limits are in the canonical review (2026-12-05).

[M2XFP: A Metadata-Augmented Microscaling Data Format for Efficient Low-bit Quantization](../papers/2026-hu-m2xfp.md): Online activation refinement, packed metadata and explicit systolic decoder/PE/encoder support. Reading scope and transfer limits are in the canonical review (2026-12-05).

[Gaussian Error Linear Units (GELUs)](../papers/2016-hendrycks-gelu.md): Exact activation definition versus approximations; source-range contracts require separate rounding and graph checks. Scope and inspected sections are recorded in the canonical review (2026-12-05).

[Sigmoid-Weighted Linear Units for Neural Network Function Approximation in Reinforcement Learning](../papers/2017-elfwing-silu.md): Primary SiLU definition for source-range reasoning; distinguish ideal nonlinearities from gated products and hardware approximations. Scope and inspected sections are recorded in the canonical review (2026-12-05).

- Refreshed 2026-12-05: [ConCeal: A Winograd convolution code template for optimising GCU in parallel](../papers/2025-chen-conceal.md). Primary abstracts: GCU Winograd partition/layout/parallel template; software speedups do not imply target-array costs.

[Hardware-Friendly Quantization via Outlier Scaling in Convolution-Attention-Based Hybrid Networks](../papers/2025-kim-hybrid-outlier-scaling.md): Abstract-level hybrid vision PTQ/outlier scaling and objective-based power-of-two approximation comparator; runtime implementation unread. Reading scope and limits are in the canonical review (2026-12-05).


- Refreshed2026-12-05: [HyQ](../papers/2024-kim-hyq.md) combines calibrated
  receiving-error scaling with an integer softmax path; its component RTL
  evaluation is not whole-network energy or autonomous runtime adaptation.

- [PhotoFourier](../papers/2023-li-photofourier.md): established pre-ADC accumulation; model-specific conversion costs.

- [li2021lowino](../papers/2021-li-lowino.md): Calibrated materialized-T and fused conversion baseline.

Additional comparator: [MosaicQuant / ZipperQuant](../papers/2026-hu-mosaicquant.md).


## LUT preparation and live correction boundary — 2026-12-06

[T-MAC](../papers/2024-wei-t-mac.md) and
[LUT-GEMM](../papers/2024-park-lut-gemm.md) construct activation-dependent
subset tables online. Compare their preparation, memory and reduction costs
with demanded carry-result reuse; a lookup identity is not a new contribution.

- Reviewed 2026-12-06: [`zhang2026tcdwc`](../papers/2026-zhang-tc-dwc.md). Fused GPU Winograd trades shared-memory/layout costs against materialized intermediates.


## Joint retention and recomputation comparator — 2026-12-06

See [LoopTree](../papers/2024-gilbert-looptree.md). Treat live numeric policies
and finite-bank service as explicit additional obligations.

- Reviewed2026-12-06: [Colbert2023](../papers/2023-colbert-upsampling-thesis.md), Sections6.4.2/6.5.1. Established unexpanded-source/resize-folding comparator; perfect-overlap GPU cost assumptions do not establish finite-array service or energy.

- Refreshed2026-12-06: [`sglang2026vaewinograd`](../papers/2026-sglang-video-vae-winograd.md): pinned video-VAE spatial F2/F4 source uses FP16 packing, cached filters and guarded causal reuse. Compare intermediate storage and quality fallback; no producer-grid INT or target-energy result is established.

- Reviewed2026-12-06: [`reed2022torchfx`](../papers/2022-reed-torch-fx.md): established graph rewriting infrastructure; visible users do not prove general alias safety or physical memory savings.

- [`oh2026qflash`](../papers/2026-oh-qflash.md): Live scales and fused integer accumulation; granularity costs.

- [FPGA QFlash](../papers/2026-lou-qflash-fpga.md): prepared quantization and live softmax state in fused HLS engines; distinct from the GPU QFlash current-scale implementation.

- [AQuant CODEC](../papers/2026-song-aquant-codec.md): Exponent-similarity and delta-quantization hardware; screened abstract, full reconstruction/scheduling costs pending.

- [Deltoris](../papers/2026-liu-deltoris.md): Temporal bit-sparse execution with cached-state and verification traffic; operator semantics and memory costs remain explicit.

- [MHDiff](../papers/2025-qi-mhdiff.md): Spatial precision/packing and reconstruction traffic comparator; official description only, full method pending.

- Reviewed2026-12-07: [wang2026spqt](../papers/2026-wang-spqt.md): SpQt jointly changes quantized layout, sparse GEMV and producer detection.

- [CentriQ](../papers/2026-jovanovic-centriq.md): live mean/range estimation with original-weight rank-1 restoration.

- [AQuant](../papers/2023-li-aquant.md): calibrated rounding borders evaluated on current activations; fused preparation remains a strong comparator.

- [SSDi8](../papers/2026-kim-ssdi8.md): persistent integer dataflow with prepared mean correction; online statistics and physical costs remain separate.

- [QUINN](../papers/2026-petrolo-quinn.md): DMA-managed near-memory dataflows, partial-output spills and measured traffic; operator/cold-cache limits remain explicit.

- [Threshold compilation](../papers/2026-berganski-multithreshold-activation-compilation.md): nonlinear fusion with explicit parameter/address costs.

- Complex-layout comparator: [vanzee2020onem](../papers/2020-vanzee-induced-complex-packing.md) — Implementing High-Performance Complex Matrix Multiplication via the 1M Method; see canonical review for accessed sections and comparison limits.
Additional comparator: [EFQ-Softmax](../papers/2026-han-efq-softmax.md) — Direct low-bit probability generation feeds numerator and denominator; historical rescaling still evaluates a row-level exponential.

- [DiT-Serve report](../papers/2025-xin-dit-serve-report.md): Denoising-level continuous batching, remaining-work priority and heterogeneous GPU attention; Chapter 3 reading.

- [vLLM-Omni diffusion batching](../papers/2026-vllm-omni-diffusion-batching.md): Pinned execution/admission documentation; batch compatibility and persistent request state are existing mechanisms.

- [SGLang H3 AdaLN cache](../papers/2026-sglang-h3-adaln-plan-cache.md): Pinned schedule-plan preparation reuses a weight pass while preserving per-plan GEMM shape; bounded cache and invalidation are explicit.

- [Ascend AdaLayerNormQuant](../papers/2026-ascend-adalayernorm-quant.md): AdaLN and dynamic quantization are already fused; internal retention is not exposed by the API.

- [vLLM dynamic norm/quant source](../papers/2026-vllm-dynamic-norm-quant-source.md): Fused replay comparator; retaining ready values in registers remains another valid baseline.

- [Work In Progress: Linear Transformers for TinyML](../papers/2024-scherer-waveformer.md): Trained integer linear attention protects the denominator stabilizer; unchanged-checkpoint runtime adaptation is a different contract.

- [Norm x Direction: Restoring the Missing Query Norm in Vision Linear Attention](../papers/2026-meng-norm-direction.md): Mapped-query norm cancellation and a changed feature map; stabilizers and finite quantized rewrites require separate analysis.

- [Data Locality Optimization of Depthwise Separable Convolutions for CNN Inference Accelerators](../papers/2019-wu-depthwise-locality.md): Pointwise/depthwise fusion with partial sums and explicit current/future buffer reservations.

- [Fusing Depthwise and Pointwise Convolutions for Efficient Inference on GPUs](../papers/2024-qararyah-fuseplanner.md): Fusion cost model includes communication, overlap and recomputation; precision-dependent fit is already considered.

- [Flash Multi-Head Feed-Forward Network](../papers/2025-zhang-flashmhf.md): Architecture-changing narrow-head FFN fusion; one tile constraint is not an impossibility result for all schedules.

Additional comparator: [SemanticDialect: Semantic-Aware Mixed-Format Quantization for Video Diffusion Transformers](../papers/2026-jang-semanticdialect.md) — Preserve the reviewed numerical, observation and implementation scope.

Additional comparator: [llvm2026scaledcontract](../papers/2026-llvm-scaled-contract.md) — Existing scale-map-aware contraction semantics; algebraic decomposition does not fix a bitwise arithmetic contract.

- [`papp2025partialpebble`](../papers/2025-papp-partial-computations-pebble.md): Partial reductions already change the I/O model; edge partitions replace unsupported vertex-partition reasoning.

- [`blelloch1993prefix`](../papers/1993-blelloch-prefix-sums.md): Associative scan and recurrence lifting are established; native rounding, summary closure and operator costs need explicit proofs.

- [`farzan2019modular`](../papers/2019-farzan-modular-parallelization.md): Existing auxiliary-summary synthesis, complexity budgets and adversarial-context storage obstruction; native arithmetic still needs explicit domain construction.

- [`roughgarden2015streaming`](../papers/2015-roughgarden-streaming-communication.md): Streaming state as a one-way message is an established acquisition-memory lower-bound method; a small completed observation does not guarantee small forward working state.
- [Stanley](../papers/1986-stanley-order-polytope.md) gives the order structure behind common-threshold compilation of many copies of one graph.
- [Rau](../papers/1994-rau-modulo-scheduling.md) explains periodic issue and dependence constraints. A resource bound needs a feasible period.
- [AOTAutograd](../papers/2022-he-aotautograd-cut.md) gives a compiler precedent for selecting a shared saved value under fusion assumptions.
- [POET](../papers/2022-patil-poet.md) jointly plans recomputation and paging, including transfer timing.

- [Wu et al.](../papers/2014-wu-layout.md) distinguish the processed vertex boundary from an edge count and explain how execution dependencies constrain order.
- [Ghazy et al.](../papers/2026-ghazy-pathwidth-deletion.md) give the deletion-to-width problem used when a position can be stored externally.
- [Hassin](../papers/1981-hassin-circulations.md) restates the classical circulation condition. A memory design argument must separately justify the time network, address assignment and sharing of service windows.

- [Hall](../papers/1935-hall-representatives.md) gives the assignment test. For a common live image, distinguish assignment to an eligible slot from moving a live value when no slot is free.

- [Kolen and Kroon](../papers/1991-kolen-class-scheduling.md) classify fixed lifetimes on dedicated and shared resources. Their L3 matrix applies to two access roles and one flexible slot class when live values cannot move.

- [Bouchez et al.](../papers/2007-bouchez-spill-everywhere.md) supply the interval integrality precedent. A partial eviction cost still needs a link to interval demand.

- [Razgon](../papers/2017-razgon-matching-width.md) relates consistent covers on consecutive cuts to pathwidth. In a streamed tensor projection, charge the storage needed to turn held inputs into live sums between those cuts.

- [Radhakrishnan, Sen and Venkatesh](../papers/2001-radhakrishnan-membership.md) bound how many independent membership tests a limited number of adaptive bit reads can support. For a tensor reader, derive the distinctions from numerical tolerance and count the full accessible word.

- [`budiu2023dbsp`](../papers/2023-budiu-dbsp.md): General incremental composition and custom primitive optimization are prior; numerical efficiency needs a specific proof.

- [`mathlib2026minmax`](../papers/2026-mathlib-monotone-minmax.md): Value commutation does not establish preservation of indices or side observations.
[SliceGPT](../papers/2024-ashkboos-slicegpt.md): Centering and affine folding are established; a change of basis across residual branches can introduce an actual additional operation.
[Layer normalization](../papers/2016-ba-layer-normalization.md): Gain, bias and native operation semantics matter when transferring ideal normalized-domain assumptions to finite errors.

- [Wang](../papers/2024-wang-approximate-counting.md) tracks the growth of count uncertainty across successive stream updates.
- [Dingyu Wang](../papers/2024-wang-multidimensional-counting.md) distinguishes coordinatewise and aggregate mean squared error for single-coordinate updates.
- [Ramya and Shastri](../papers/2025-ramya-roabp-order.md) relate exact algebraic width to the rank across a layout cut for a quadratic family. Counting finite states inside each reduction requires a separate argument.

- [Bella et al.](../papers/2013-bella-nested-product.md) separate decomposition and application costs for structured matrices using short Householder transformations.

[TransformerLens value-bias folding](../papers/2022-nanda-transformerlens-value-bias.md)
is the unit-mass checkpoint precedent for moving a value-space constant
through the output projection. An activation-dependent center instead
needs a live contraction and a mass-aware residual.
