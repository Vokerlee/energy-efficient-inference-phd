# 03 — Efficient hardware im2col and convolution mapping

[MobileNetV2](../papers/2018-sandler-mobilenetv2.md) and its
[checkpoint](../papers/2026-timm-mobile-trace.md) give a pointwise
projection where the reduction width exceeds a tile and the
producer may use the same matrix engine.

## How much information must cross an unfinished window?

[Online convolution](../papers/2025-andersson-online-convolution.md) starts from
an encoder of observed inputs. [Stencil I/O](../papers/2012-hupp-star-stencils.md)
and [direct convolution](../papers/2022-chen-convolution-communication-bounds.md)
specify what must be resident or evaluated. Check those premises before
transferring a bound to a coded stream with a different spatial order.

[Boundaries of square grids](../papers/2025-wang-path-products.md)
and [partial matching width](../papers/2017-razgon-partial-matching-width.md)
suggest cuts to examine. To charge bits, show that the numerical
output distinguishes the earlier sites across such a cut. Then test
[patch scheduling](../papers/2021-lin-mcunetv2.md) with its
actual repeated work before requiring more physical memory.

[Retiming with shared fanout](../papers/1991-leiserson-retiming.md)
gives the weighted maximum over shared consumers. When moving a strip
boundary through a graph, first check whether one numerical record
can actually serve those consumers.

[TAESD](../papers/2026-ollin-taesd.md) gives a different decoder
boundary. A ReLU restricts the activation alphabet before convolution.
Another ReLU follows the skip addition. Check input support and
output distinguishability separately.

[Oriented crossings](../papers/2026-zhang-oriented-flows.md)
and [planar cuts](../papers/2023-erickson-planar-cuts.md)
suggest how to count windows that remain informative in the
presence of sparse exceptions. Account for dependence between
overlapping neighborhoods and for which way a path may move.

## Other mapping comparisons

[Dickenstein and Tobis](../papers/2009-dickenstein-additive-edge-labelings.md) show how cycles affect reconstruction from modular pair sums. For bounded activations check integer boundaries before treating a missing rank as a saved word.

[Liu et al.](../papers/2019-liu-uniform-volume-cnn.md) reuse spatial convolution with temporal accumulation. Compare this option before attributing an advantage to a separate volume path.

[Ju and Solomonik](../papers/2020-ju-fast-bilinear-convolution.md) give the bilinear rank and transform baseline. The supported operand width determines how many narrow products that baseline costs.

[Convolution spectra](../papers/2019-sedghi-convolution-singular-values.md): Spatial operator structure differs from a reshaped kernel; the reviewed exact Fourier result uses wraparound boundaries.

[Bipartite matching and covers](../papers/1931-konig-graphs-matrices.md): Derive actual source-pair geometry before applying a matching certificate to reusable convolution cells.

[Local histogram algebra](../papers/2022-sporring-local-histogram-algebra.md): Existing overlap partitioning is a strong baseline for source-view statistics; hardware deadlines and native numerical claims remain separate.

[Binary local histograms](../papers/2022-sporring-binary-local-histograms.md): Shared source values constrain count sequences across windows; independently admissible counts need not form a realizable stream.

[Window reconstruction](../papers/2017-alpers-window-reconstruction.md): Count-consistency complexity is established in discrete tomography; retain the exact measurement and overlap assumptions.

[Overlapping sequence constraints](../papers/2008-maher-sequence-flow.md): Existing interval-count and sliding-sum formulations distinguish feasible source statistics from independent per-window bounds.

[Janson](../papers/2004-janson-partly-dependent-sums.md) supplies classical
dependency-graph background for errors reused across logical source windows;
physical window separation alone need not remove aliases.

Additional comparator: [Modulo operation unit](../papers/2022-liu-modulo-operation-unit.md) — Existing shift/compare/subtract hardware; recheck widths and rates for wide inverse results.

Live-overflow comparator: [shahar2025winogradoverflow](../papers/2025-shahar-dynamic-winograd-overflow.md) — Disclosed current overflow thresholds, shift counters and eight-bit Winograd; compensated scale is distinct from recovered low bits.

Additional comparator: [parger2022deltacnn](../papers/2022-parger-deltacnn.md) — Sparse incremental inference already addresses state, masks and floating-point drift with periodic resets.

Additional comparator: [Li et al.](../papers/2025-li-unified-input-winograd.md) — Unified-input decomposition and reuse loader.

Additional comparator: [HAWC](../papers/2022-xie-hawc.md) — FP16 blocked transform-to-matrix layout; distinguish CPU locality from array service.

Additional comparator: [Diffy](../papers/2018-mahmoud-diffy.md) — Focused manuscript reading now covers differential reconstruction, producer-side delta storage and dynamic group-width headers; target arithmetic equivalence remains unverified.

Additional technical disclosure: [gong2021winogradcalibration](../papers/2021-gong-winograd-calibration.md) — Calibrated transformed-domain scales and FP32 quantize/dequantize operations; distinguish live integer transforms and exact path compatibility.

Additional comparator: [choi2018jointwinograd](../papers/2018-choi-joint-spatial-winograd.md) — One compressed model for spatial and Winograd deployment; joint regularization, codebook fine-tuning and domain-specific pruning are preparation costs.

Reviewed: **2026-11-08**. Targeted review of six additional primary papers,
shared architecture sources, and official implementation documentation.
The goal is to identify efficient alternatives under stated conditions.

## Current conclusion

There is no established implementation that is best for all convolution shapes,
memory systems, and array modes. For our systolic focus, the strongest starting
comparisons are explicit lowering, bounded/tiled lowering, and late streaming
generation with reuse. Quantization belongs in this same comparison because its
placement changes reuse, statistics, and representation lifetime.

## Approaches and trade-offs

| Approach | Materialized data | Main opportunity | Main cost or restriction |
|---|---|---|---|
| Full explicit im2col | Expanded windows | Simple dense GEMM baseline | Copy traffic and storage |
| Compact/partial lowering | Smaller intermediate | Limit expansion and working set | More/smaller GEMMs and setup |
| Indirect convolution | Addresses rather than copied values | Reuse original activation storage | Pointer traffic and specialized kernel |
| Implicit GEMM | Construct operand tiles during loads | Avoid a full expanded matrix | Address generation and load/reuse scheduling |
| Streaming hardware feeder | Local line/patch state | Reuse overlapping windows near the array | Buffering, banking, and supported patterns |
| Direct convolution mapping | Original tensor plus local reuse | Avoid general lowering overhead | Different mapping/dataflow requirements |

Evidence: [MEC](../papers/2017-cho-mec.md),
[Indirect Convolution](../papers/2019-dukhan-indirect-convolution.md),
[SPOTS](../papers/2022-soltaniyeh-spots.md),
[late IM2COL](../papers/2020-liu-sparse-systolic-tensor-array.md), and
[Fornt et al.](../papers/2023-fornt-on-the-fly-im2col.md).
NVIDIA's [CUTLASS convolution documentation](https://docs.nvidia.com/cutlass/latest/media/docs/cpp/implicit_gemm_convolution.html)
describes constructing implicit-GEMM tiles during loading; it is implementation
documentation, not evidence of an energy ranking against an ASIC feeder.

[Gemmini](../papers/2021-genc-gemmini.md) supplies a full-system context.
“On-chip im2col” is insufficient detail: identify whether expansion happens
before or after the storage/bandwidth boundary we intend to optimize.

## Window length and fixed-size hardware

For conventional grouped convolution, a logical reduction contains:

```text
K = kernel_height * kernel_width * (input_channels / groups)
M = batch * output_height * output_width
N = output_channels / groups       # per-group GEMM
```

These are algebraic dimensions; layout may transpose them.

A 3×3 or 5×5 spatial window has 9 or 25 values **per input channel**.
Depthwise reductions can therefore be short. Your hardware can also process
channel-wise windows in short vectors and accumulate channels separately.
The review must preserve that actual mapping rather than assume a full
multi-channel window fits one operation.

Unused positions can arise from:

- image-boundary padding;
- short vectors packed into wider physical slots;
- grouping represented through block-diagonal matrices;
- numerical zeros in real activations;
- zeros introduced by quantization or pruning.

These have different causes and exploitable granularities. Dilation changes
sample coordinates; it does not require physically inserting zeros in the input
stream. A dense block-diagonal embedding can create substantial artificial work
that a group-aware mapping avoids.

[FuSeConv](../papers/2021-selvam-fuseconv.md) demonstrates the mapping problem,
but changes the operator and training. It is not an interchangeable exact
convolution baseline.

## Quantize before or after generating windows?

This is a proposed comparison derived from the reviewed mechanisms.

**Before expansion:** quantize a source activation once and reuse it in multiple
windows. Benefits depend on shared compatible scales, retained representation,
and the position of the quantizer relative to storage. Coarse source groups may
lose precision compared with local window groups.

**After expansion:** choose scales for the actual consumer group. This can better
match window values, but may repeat statistics/conversion for overlapping inputs.
If scales differ by window, a single original value can acquire different
quantized approximations in its different uses.

**Joint generation and adaptation:** line/patch storage might support incremental
statistics or reuse of already converted values. A causal implementation must
account for when all required values arrive, eviction, replay, and scale changes.
This is a candidate investigation, not an established novelty claim.

For all placements, K-block scales must be reconciled during accumulation.
Different window packing must preserve outputs and group boundaries; reusing
statistics alone does not guarantee that the quantized computation is equivalent.

## Connections with sparsity

[SPOTS](../papers/2022-soltaniyeh-spots.md) already couples hardware lowering with
zero-block tags. [S2TA](../papers/2022-liu-s2ta.md) supplies a structured-sparsity
comparison. Our evaluation must count tag generation and the exact transfers or
issued operations avoided.

Deterministic padding can be recognized from coordinates. Data sparsity requires
inspection or trustworthy metadata. Neither a high element-zero fraction nor a
short kernel proves that an entire physical block can be skipped.

## How to identify the most efficient variant

Use one fixed array/memory budget and a sweep covering:

- 1×1, 3×3, 5×5, rectangular kernels, stride, dilation, and boundary-heavy inputs;
- standard, grouped, and depthwise convolutions;
- channel counts and output sizes around physical alignment boundaries;
- numerical precision, scale groups, and conversion placement.

For each variant collect source reads, expanded writes, local-buffer accesses,
address/control actions, scale/tag traffic, issued MACs, utilization, cycles,
and peak storage. Distinguish estimated energy from measured energy. Include
setup and scheduling costs for small workloads.

First verify exact mappings against convolution outputs. Then apply actual
quantization/sparsity interventions and evaluate complete-model quality.
Keep operator replacements and retraining in a separate experimental category.

The first portable prototype should compare a small number of these mappings;
chip-simulator programming remains final validation work.

## Implementation source for implicit lowering

Supplement reviewed **2026-11-15**. The canonical [CUTLASS documentation review](../papers/2026-nvidia-cutlass-kernels.md)
records the versioned source behind the implicit-GEMM path. It complements
explicit bounded lowering for semantic checks; neither execution path by itself
establishes ASIC feeder energy or a universal mapping advantage.

## Search record and limits

Web searches on **2026-11-08** covered “hardware im2col,” “SPOTS,” “on-the-fly
im2col Fornt,” “Sparse Systolic Tensor Array,” “MEC convolution,” “Indirect
Convolution,” and “FuSeConv.” Full-text focus: lowering location, buffers,
reuse, supported patterns, and evaluation boundaries.

Recent/adjacent candidates needing further full-text assessment include
[p-im2col](https://ieeexplore.ieee.org/abstract/document/9650846) and
[OMEC](https://www.sciencedirect.com/science/article/pii/S1383762126002316).
Their search visibility is recorded without adopting their numerical claims.

No common-hardware experiment was performed. Cross-paper figures cannot
identify a global winner, and the combination of feeder reuse and adaptation
requires a dedicated novelty search before a PhD claim.

## Bitmap lowering and the sparse multiplier

Supplement reviewed **2026-11-14**. [Dual-side Sparse Tensor Core](../papers/2021-wang-dual-side-sparse-tensor-core.md)
performs im2col on bitmap structure and fetches corresponding nonzeros for an
outer-product-oriented consumer. It demonstrates that sparse lowering must
match the compute primitive and sparse format.

Its bitmap-lowering comparison is faster than the tested CSR alternative,
but does not make sparse lowering universally cheaper than dense lowering.
Compare the entire convolution path, including formation, metadata, index
work, traffic, and matrix execution at the actual activation pattern.

For quantized activations, regenerate the sparse representation at the stage
where zeros are defined, preserve zero-point semantics, and keep physical
padding separate. Short spatial windows do not by themselves establish either
compressibility or profitable sparse execution.

## Microscaling reuse and short-vector boundaries

Supplement reviewed **2026-12-01**. [Mori et al.](../papers/2024-mori-edge-winograd.md)
implement integer F4 input transforms and requantization on an edge GPU.
Clipping is learned during training. Integer transformations alone are prior
art; a live controller needs separate quality and dataflow comparisons.

Supplement reviewed **2026-12-01**. [Shi et al.](../papers/2019-shi-winograd-super-resolution.md)
already combine phase decomposition, Winograd and FPGA execution for
transposed convolution. Their zero-insertion operator differs from nearest2;
neither this distinction nor a new application alone establishes novelty.

Supplement reviewed **2026-12-01**. [Sassie et al.](../papers/2026-sassie-vulkan-denoising.md)
provide a fused nearest2 implicit-convolution baseline that never stores the
expanded image. Charge savings relative to such fusion, not only an explicit
upsampling allocation. Their GPU latency does not quantify our target energy.

Supplement reviewed **2026-11-23**. [MicroQonv](../papers/2026-facq-microqonv.md)
already quantizes before modified lowering. Its square-block formulation also
makes the scale-application direction part of the compute contract. Compare
with that mechanism, not only an expanded full-precision im2col baseline.

Refresh **2026-12-01**: its Introduction also explicitly identifies different
quantized values for copies of one activation in different lowering groups.
Treat duplicate-value consistency as prior art. A narrower producer-aware
Winograd comparison must test transform-zero preservation and actual shared
reader costs rather than claim quantize-before-expansion as a new algorithm.

[Zhou et al.](../papers/2021-zhou-implicit-convolution.md) provide a channel-first
implicit algorithm: nine spatial taps do not imply a nine-element complete
reduction when multiple input channels belong to the group. A feeder that
issues each channel separately is a particular mapping, requiring an explicit
merge of its output partial sums.

[LMAI2C](../papers/2025-li-lmai2c.md) trades external traffic for local reuse;
[Wu et al.](../papers/2025-wu-data-reused-im2col.md) distinguish multiple reuse
levels, with important stride restrictions. [CompAct](../papers/2019-zhang-compact.md)
compresses on-chip storage while restoring the dense stream before execution.
Thus compressed bytes, invalid input positions and skipped array operations
must remain separate counters.

The [CNN-LSTM accelerator](../papers/2026-chen-sleep-dynamic-quantization.md)
already combines memory reuse with online range collection, although its CNN
ranges are static and its live quantization serves LSTM/MLP inputs. This is
hardware prior art, not merely a software simulation.

For combined quantization/sparsity mechanisms include
[OverQ](../papers/2021-zhao-overq.md): spare zero slots already carry extra
activation range/precision bits. Deterministic window padding is a different
source of slots, but does not alone establish novelty or legal routing.

The targeted search covered microscaling before lowering, overlapping-window
statistics, implicit/channel-first convolution, zero-slot overwrite and recent
hardware reuse with dynamic quantization. Full-text review remains pending for
Wu et al.; no exhaustive novelty clearance is implied. Matching scale groups,
valid masks, weight delivery and partial-sum costs is necessary before claiming
an advantage for a combined mechanism.

## Spatial feedback also has a hardware history

Supplement reviewed **2026-11-23**. [Dither NN](../papers/2019-ando-dither-nn.md)
already co-designs spatial activation-error feedback with PE scheduling and
convolutional consumers. Quantizing before overlapping-window generation does
not make residual feedback itself new. Compare scan order, state, training
requirements and the consumer's filtering, alongside representation reuse.

## Upsampling without explicit expanded tensors

Supplement reviewed **2026-11-23**. [Colbert et al.](../papers/2021-colbert-upsampling.md)
already fold nearest-neighbor duplication into prepared weights, reducing2x
resize-plus3x3 arithmetic to4/9 of its original dense MAC count. This is a
baseline, not a new decomposition. [Sestito et al.](../papers/2021-sestito-flexible-convolution.md)
provide a distinct online remapping implementation for zero-insertion transposed
convolution. Check border/phase ordering, numerical formats, array utilization,
weight growth and buffering; modeled energy is not target-chip measurement.

## Transform alternatives to direct lowering

Reviewed **2026-11-24**. [NVDLA v1](../papers/2026-nvidia-nvdla-winograd.md) and
[tap-wise Winograd](../papers/2022-andri-tap-wise-winograd.md) show established
convolution-transform datapaths. Compare against these as well as explicit
im2col; do not use a needlessly materialized lowering as the only baseline.

[Layer-dependent Winograd tile fusion](../papers/2021-ji-winograd-tile-fusion.md),
reviewed at abstract/excerpt scope **2026-11-24**, is an existing shape-selection
comparator alongside lowering and fixed-tile algorithms.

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


## Modern GPU baseline and algorithm support

Reviewed **2026-11-30**. [cuDNN documentation](../papers/2026-nvidia-cudnn-convolution.md)
distinguishes implicit GEMM from explicit im2col and transform-based algorithms.
Avoid treating an expanded im2col allocation as the only modern direct baseline.
The version9.22.0 restriction on `FWD_ALGO_WINOGRAD` for Hopper and later applies
to that named legacy algorithm; it is not a universal hardware impossibility.
Availability, parameter-based selection and measured speed are distinct claims.

The pinned [CUTLASS record](../papers/2026-nvidia-cutlass-kernels.md) includes
a Blackwell SM100 convolution example using implicit-GEMM TMA/MMA scheduling.
GPU support does not decide the best mapping for a fixed-vector custom array.


## Video convolution mapping precedents, 2026-11-30

[Lin et al.](../papers/2021-lin-3d-winograd.md) already combine3D Winograd
and low-bit FPGA execution; the current reading covers abstracts/tables only.
[Biookaghazadeh et al., Section3.2](../papers/2021-biookaghazadeh-multi-fpga.md)
show that frame/channel scheduling and weight capacity affect3D convolution
reuse. A third transform axis cannot be evaluated only by multiplication count.


## Generative video decoders, 2026-11-30

[LTX-Video](../papers/2024-hacohen-ltx-video.md) and
[Wan](../papers/2025-wan-team-video.md) supply3D convolution workloads beyond
image decoding. First-frame handling, causal caches, chunk boundaries and
timestep conditioning constrain admissible transformations. Their papers do
not establish the eligible MAC or energy fraction of a later checkpoint.

## Configurable Winograd datapaths are an existing baseline

Reviewed **2026-12-01**. [WinoGen](../papers/2024-li-winogen.md) provides
controller-selectable supported tile/kernel sizes, pipelined add/shift
transforms, explicit buffers and resource/latency modeling. Distinguish such
configuration from live source-dependent numerical eligibility; include both
buffer and transformation costs when comparing matrix input work.
## Banked planar access for shared Winograd resources

[WinoCNN](../papers/2021-liu-winocnn.md), Section IV-C, is a concrete
bank/address/reuse comparator. Changing algorithms cannot create read ports;
validate channel and spatial concurrency against the actual feeder mapping.

## Decomposition counts require matching geometry

[Sreya et al.2022](../papers/2022-sreya-winograd-pe.md) reports nearby
stride/decomposition counts with consistency limitations. A matching
multiplication count is not evidence that two kernels solve the same problem.



## Exact residue-domain integer filtering

[Liu and Mattina 2020](../papers/2020-liu-residue-winograd.md) is a strong baseline for large-tile integer Winograd without transform clipping. Multiple residue products and a sufficient signed reconstruction range are required; include modular conversion, additional weight planes, buffering and reconstruction rather than counting only the smaller transform grid.

Reviewed **2026-12-01**. [Method and apparatus for efficient winograd convolution](../papers/2021-lg-efficient-winograd.md): Winograd affine parameters and QAT without bit expansion are existing disclosure. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-02**. [Pan, Tuzi and Gope: quantized Winograd disclosure](../papers/2026-pan-quantized-winograd-patent.md) separates prepared transform scales from live activation ranges and matches arithmetic dimensions to integer instructions.


## Sparse Winograd Convolutional neural networks on small-scale systolic arrays — 2026-12-02

[Canonical review](../papers/2018-shi-sparse-small-systolic-winograd.md). Sparse Winograd, recursive memory layout and small-array co-design; fixed-model FPGA scope. Separate the inspected mechanism, original evaluation scope and any proposed transfer to another datapath.


## Searching for Winograd-aware Quantized Networks — 2026-12-02

[Canonical review](../papers/2020-fernandez-marques-winas.md). Prepared Winograd-aware precision/tile/algorithm search; transform overhead and static selection are established. Keep original preparation, error source and cost scope explicit before transferring conclusions.

## Symbolic Fourier lowering is an existing alternative

[SFC](../papers/2024-he-symbolic-fourier-convolution.md), reviewed 2026-12-02. Compare complete output regions and charge circular-to-linear corrections, real-product decomposition and expanded weights before choosing a convolution mapping.

## Symbolic transform implementation baseline

[Mazaheri et al.](../papers/2020-mazaheri-symbolic-winograd.md) establish symbolic recipes and CSE; charge storage and changed rounding explicitly.

- [`ware2024winogradconversion`](../papers/2024-ware-winograd-conversion-pipeline.md): Hardware exponent search and buffered integer Winograd conversion.

- [`mcquillan2022bufferaddress`](../papers/2022-mcquillan-convolution-buffer-addressing.md): Kernel-dependent bank rotation, packed-word formats and layer control are existing disclosure.

- [`shen2026wavefront`](../papers/2026-shen-wavefront-datapath.md): Bank/byte addressing, padding validity and locally reconstructed overlap streams; RTL/FPGA scope.

- [`gui2026airwino`](../papers/2026-gui-airwino.md): Indexed primary excerpts describe 2D/3D ARMv8 Winograd; full method and target-hardware transfer remain unreviewed.

- [`lan2017winograd3dgpu`](../papers/2017-lan-winograd-3d-gpu.md): Established tensor-product3D transforms, separate-coordinate matrix products and inverse-transform overhead; GPU timing is not target-array cost.

- [`qin2025lowrankwinograd`](../papers/2025-qin-low-rank-winograd-3d.md): Final2025letter plus supplement combine trained low-rank3D Winograd updates, coordinate-column sparsity and compact ARM inference. Do not equate arithmetic-reduction ratios with hardware cycles.

- Refreshed 2026-12-04: [NVDLA CMAC/CACC](../papers/2026-nvidia-nvdla-winograd.md) places Winograd inverse post-additions before buffered accumulation. Assembly-SRAM feedback, prefetch and backpressure are strong output-lifetime baselines; not every coordinate requires a separate spill.

[solimine2026precisionmemory](../papers/2026-solimine-precision-memory.md): Precision-dependent bandwidth, packing and SRAM skew layout can change the ranking of compute-array architectures. Scope/assumptions are in the canonical review.

[Sigmoid-Weighted Linear Units for Neural Network Function Approximation in Reinforcement Learning](../papers/2017-elfwing-silu.md): Primary SiLU definition for source-range reasoning; distinguish ideal nonlinearities from gated products and hardware approximations. Scope and inspected sections are recorded in the canonical review (2026-12-05).

- Refreshed 2026-12-05: [WiFlow: A Precision-Scalable DNN Training Accelerator Through Winograd Algorithm and Dataflow Co-Design](../papers/2026-wang-wiflow.md). Abstract-only training comparator for precision-scalable Winograd, channel augmentation and hierarchical reuse; detailed live policy unread.

- Refreshed 2026-12-05: [Win-CIM: A Winograd-optimized full-Digital Computing-in-Memory accelerator for general convolution in CNNs](../papers/2026-xiao-win-cim.md). Abstract-only GWino/digital-CIM/RISC-V comparator; live activation policy and full-system cost remain unread.

  Primary indexed section excerpts refreshed2026-12-08 place preprocessing and
  reconstruction on the processor. Compare transform placement and delivery
  explicitly; the multiplication-efficiency figure is not whole-inference
  efficiency. Full GWino derivation and live quantization policy remain unread.

- Refreshed 2026-12-05: [A high-energy-efficiency object detection accelerator based on the winograd algorithm and deep configurable row cache](../papers/2026-xue-winograd-row-cache.md). Publisher snippets: configurable Winograd row buffers and layer-dependent reuse with INT8; exact runtime range/precision policy unread.

- Refreshed 2026-12-05: [A Winograd-Convolution-Based Accelerator on FPGA for Real-time Object Detection with Effective On-chip Buffer Access Patterns](../papers/2025-lee-winograd-buffer.md). Institutional abstract: stride-two Winograd/tile access and PTQ; compare inter-layer layout costs, not just multiplication counts.

- Refreshed 2026-12-05: [ConCeal: A Winograd convolution code template for optimising GCU in parallel](../papers/2025-chen-conceal.md). Primary abstracts: GCU Winograd partition/layout/parallel template; software speedups do not imply target-array costs.

- Refreshed 2026-12-05: [`lin2021asymmetricmac`](../papers/2021-lin-asymmetric-mac-hardware.md) explicitly discloses two-sided affine Winograd correction in hardware. A current-input legality/cost policy remains a separate question.

- Refreshed 2026-12-05: [`lai2023arraywinograd`](../papers/2023-lai-array-winograd.md) gives an abstract-level hardware comparator for Winograd/kernel decomposition and configurable precision; exact multiplier and live-control details remain unread.

[Bell–Garland sparse vector kernels](../papers/2008-bell-garland-spmv.md): ELL/HYB padding and gather costs are established; transfer limits are explicit (2026-12-05).

- Refreshed2026-12-05: [`guo2025winogradcim`](../papers/2025-guo-winograd-hybrid-cim.md): Winograd/standard CIM with input sharing, bit-serial preprocessing and overlapped inverse work; indexed manuscript, figures unread.

- Refreshed2026-12-05: [`wong2021bfpwinograd`](../papers/2021-wong-bfp-winograd.md): Related thesis Sections4.1–4.6 disclose spatial-channel BFP, integer transforms and buffered reuse; producer-pixel ownership remains a separate comparison.


- Feeder refresh2026-12-05: [Andri](../papers/2022-andri-tap-wise-winograd.md)
  explicitly prices transform parallelism, repeated intermediate reads and rate matching.


- [NVIDIA TMA im2col](../papers/2026-nvidia-tma-im2col.md) provides descriptor-driven
  gathering; match its layout and transfer constraints before comparison.

- [QUICK: Quantization-aware Interleaving and Conflict-free Kernel for efficient LLM inference](../papers/2024-kim-quick.md): Offline weight interleaving avoids dequantized shared-memory writeback; compare dynamic activation writer costs separately.

- [Optical Winograd disclosure](../papers/2023-mehrabian-optical-winograd-disclosure.md): inverse before ADC already described.

- [li2021lowino](../papers/2021-li-lowino.md): Calibrated materialized-T and fused conversion baseline.

- Reviewed 2026-12-06: [`yuan2026sparsewinograd`](../papers/2026-yuan-sparse-winograd-fpga.md). Public sparse matching/scoreboard algorithms; full text and precision controller unread.

- Reviewed 2026-12-06: [`zhang2026tcdwc`](../papers/2026-zhang-tc-dwc.md). Fused GPU Winograd trades shared-memory/layout costs against materialized intermediates.


## Padding as a same-precision layout control — 2026-12-06

See [CUDA shared-memory padding](../papers/2026-nvidia-shared-memory-padding.md).
Separate layout-induced conflict changes from numeric-format effects.

- Reviewed2026-12-06: [Colbert2023](../papers/2023-colbert-upsampling-thesis.md), Sections6.4.2/6.5.1. Established unexpanded-source/resize-folding comparator; perfect-overlap GPU cost assumptions do not establish finite-array service or energy.

- Refreshed2026-12-06: [`sglang2026vaewinograd`](../papers/2026-sglang-video-vae-winograd.md): pinned video-VAE spatial F2/F4 source uses FP16 packing, cached filters and guarded causal reuse. Compare intermediate storage and quality fallback; no producer-grid INT or target-energy result is established.

- [CoDR](../papers/2021-khadem-codr.md): combined weight reuse with stationary inputs/outputs; prepared encoding and metadata costs distinguish it from live activation-range control.

- Reviewed2026-12-07: [park2020winogradzeroskip](../papers/2020-park-winograd-zero-skip-disclosure.md): Winograd zero-density control with explicit accumulator-write costs.

- Reviewed2026-12-07: [zhang2020multimodeconv](../papers/2020-zhang-multimode-convolution-disclosure.md): Producer-side statistics select sparse direct convolution or Winograd.

- Refreshed 2026-12-08: [Beyond linear polynomials](../papers/2019-barabasz-nonlinear-polynomial-winograd.md) broadens the Winograd transform/accuracy comparator; simulated BF16 recognition and product counts do not establish fixed-array traffic or energy.

- Reviewed2026-12-09: [Inline Winograd weight generation](../papers/2019-janedula-inline-winograd-weights.md)
  splits compact kernel preparation from hardware shift/add expansion. Include
  this baseline when pricing different convolution paths: fully expanded weights
  need not all be fetched from backing memory. Independently quantized weight
  codes, intermediate widths and current activation scales need separate checks.

- [WO2020135093A1](../papers/2020-yi-winograd-overflow-transform-scaling.md): primary Figure 2 checks current transformed-input overflow and jointly rescales input/weight transforms; finite exactness and prepared-weight costs remain distinct.

- [WO2024224534A1](../papers/2024-ntt-clipping-aware-winograd.md): primary Figure 8 uses measured clipping to change subsequent scales or disable Winograd, with explicit later-frame feedback and prepared thresholds.

- [Arithmetic Packing on Wide Integer Datapaths in DSP Primitives of Modern FPGA Devices](../papers/2026-borntraeger-arithmetic-packing.md): Signed DSP packing, paid spill tracking and convolution input generation; fixed array ports remain a separate constraint.

- [Data Locality Optimization of Depthwise Separable Convolutions for CNN Inference Accelerators](../papers/2019-wu-depthwise-locality.md): Pointwise/depthwise fusion with partial sums and explicit current/future buffer reservations.

- [Fusing Depthwise and Pointwise Convolutions for Efficient Inference on GPUs](../papers/2024-qararyah-fuseplanner.md): Fusion cost model includes communication, overlap and recomputation; precision-dependent fit is already considered.

- [DWM](../papers/2020-huang-dwm.md): small-kernel and stride decomposition; finite quantized product refinement requires a separate contract.

- [FlashFFTConv: Efficient Convolutions for Long Sequences with Tensor Cores](../papers/2024-fu-flashfftconv.md): Matrix-factorized FFT with fusion, real symmetry and frequency sparsity; cost includes utilization and I/O.

- [Band-limited Training and Inference for Convolutional Neural Networks](../papers/2019-dziedzic-band-limited-cnn.md): Includes adaptive spectral-energy retention; input energy, output error and hardware energy are different quantities.

- [`wen2026spectralrram`](../papers/2026-wen-rram-spectral-convolution.md): Hermitian redundancy halt and prepared variability-aware domain mapping; current-input quality stopping is a different contract.

- [`ning2019deepreuse`](../papers/2019-ning-deep-reuse.md): Online centroid-product reuse; source similarity, clustering and cache overhead are explicit controls.

- [`cicek2022generalreuse`](../papers/2022-cicek-general-reuse.md): Hardware LSH similarity discovery, centroid caches and streaming unfolding already support computation reuse.

- [`chen2022convolutionbounds`](../papers/2022-chen-convolution-communication-bounds.md): Mixed-width convolution communication bounds and shared-input/separate-accumulator mapping already exist.

- [`dinh2023mappers`](../papers/2023-dinh-tensor-mappers-lower-bounds.md): Existing tensor communication/mapping program, with an explicit precision-dependent restriction on partial-sum storage.

- [`qin2018diagonalwise`](../papers/2018-qin-diagonalwise-refactorization.md): Existing diagonal embedding and channel grouping; retain direct vector and preparation controls.

- [`gopalakrishnan2020hfnet`](../papers/2020-gopalakrishnan-hfnet.md): Toeplitz/block layouts and halo footprint optimization are existing crossbar mapping analyses.

- [`ferrari2023sconv`](../papers/2023-ferrari-sconv.md): On-demand expansion, shift-based packing and pointwise bypass strengthen the convolution baseline.

- [`anam2012throughputconv`](../papers/2012-anam-throughput-convolution.md): A statistics-driven quantization/packing layer before an unchanged convolution core is explicit prior.
