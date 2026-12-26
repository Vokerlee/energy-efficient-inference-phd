# 15 — Modern neural accelerator memory hierarchies and matrix/vector execution

For two independently held operands, [product statistics](../papers/2018-woodruff-distributed-product-statistics.md)
and [separate quantizers](../papers/2024-ordentlich-optimal-matrix-quantization.md)
specify different outputs and receivers. If the owner of the left operand
keeps it, a [protocol rectangle](../papers/2016-rao-protocol-rectangles.md)
can contain several correct answers. For uniform error,
[half-differences](../papers/1997-ball-convex-geometry.md)
and [polar volume](../papers/2013-bianchi-kelly-polar-volume.md)
bound the inputs still possible. [Subspace covers](../papers/1997-szarek-metric-entropy.md)
price a description of the relevant directions.

[Peak memory scheduling](../papers/2023-jin-peak-memory-scheduling.md): Weighted allocation and last-release events already model the lifetime of shared outputs. The memory consequences of a lowering depend on its allocation units and reader graph.

[Apple AMX overlap implementation](../papers/2025-zhou-amx-performance.md): Existing in-place overlap relies on masks and retained output-register values.

[FlatPack](../papers/2022-eldstal-ahrens-flatpack.md): Metadata residency, split blocks and compressed-size changes can increase traffic; no SRAM access unit or energy is transferred from its main-memory system.

[Block128 dispatch RFC](../papers/2026-wang-block128-dispatch-rfc.md): Late destination scales, explicit wire/GEMM layouts and fused receiver conversion are prior; contributor-reported validation is not a reproduced release result.

[`torreshuitzil2013extrema`](../papers/2013-torres-huitzil-extrema-hardware.md): Regular window-statistic pipelines are prior; memory timing and retained intermediates must be priced for a feeder application.

[`harinarayan1996cubes`](../papers/1996-harinarayan-materialized-cubes.md): Budgeted derived-view retention is established; numerical closure, observation lifetime and physical access costs require separate constructions.

[`sadi2024onlinefp8`](../papers/2024-sadi-online-fp8-bias.md): Memory-controller observation and conversion provide a concrete placement comparator; numerical and memory-domain limits are recorded in the canonical review.

[Diospyros](../papers/2021-vanhattum-diospyros.md): Vector data-movement synthesis assumes flexible shuffles and evaluates cycles with ideal unit-delay memory; preserve those limits when comparing banked feeders and matrix issue paths.

[D-Legion](../papers/2026-abdelmaksoud-d-legion.md) supplies a combined
precision/reuse/reduction comparator with explicit local partial-sum storage.

Additional comparator: [TR-ABFT](../papers/2026-hua-tr-abft.md) — Idle-channel and scheduled check-tile reuse already exist.

Additional comparator: [Lynx transfer](../papers/2026-han-lynx-progressive-transfer.md) — Anchor/residual storage and decompression differ from native integer operands.

Additional comparator: [DualQuant](../papers/2026-salmani-dualquant.md) — Fused rescaling still consumes arithmetic, metadata and delivery resources.

Additional comparator: [kashikar2023exponentsharing](../papers/2023-kashikar-exponent-sharing.md) — Older lossless weight exponent-sharing comparator; abstract only, exact encoding and hardware details unavailable.

Additional comparator: [fan2026zipserv](../papers/2026-fan-zipserv.md) — Prepared exponent windows, BF16 escapes and fused Tensor Core register decoding; compare actual activation preparation and layout.

Additional comparator: [zhang2025dfloat11](../papers/2025-zhang-dfloat11.md) — Prepared Huffman exponent coding with exact BF16 reconstruction; metadata and materialization are explicit costs.

Additional comparator: [Modulo operation unit](../papers/2022-liu-modulo-operation-unit.md) — Existing shift/compare/subtract hardware; recheck widths and rates for wide inverse results.

Additional comparator: [sakellariou2026rnsisa](../papers/2026-sakellariou-representation-adaptive-isa.md) — Prepared layer precision maps to gated residue subsets; ISA and auxiliary-unit costs are explicit.

Additional comparator: [jain2026act](../papers/2026-jain-act-isa-backends.md) — ISA-derived backend generation with conditional rewrites and separate cost-model selection.

- [Sign Bit Reduction](../papers/2005-saneei-sign-bit-reduction.md): direct
  arithmetic on an alternative signed representation is an existing comparator;
  complete multiplier equations and transfer costs remain to be inspected.

- [Classic Bus-Invert](../papers/1995-stan-bus-invert.md): polarity selection,
  width-dependent average activity, segmentation and paid codec overhead.
  Its random-data analysis does not measure our on-chip operand path.

Resource-policy comparator: [li2025combinatorialrental](../papers/2025-li-combinatorial-ski-rental.md) — SOAC purchase paths and prediction-augmented control; inspected assumptions use known additive rentals/submodular purchase costs and an unknown horizon.

Resource-policy comparator: [zhang2020combinatorialrental](../papers/2020-zhang-combinatorial-ski-rental.md) — Existing combinatorial rent-or-buy; check rental submodularity, upgrading and irreversible-state assumptions before transferring guarantees.

Additional comparator: [machgen2026openvc](../papers/2026-machgen-open-vc-attention.md) — Pinned ExpCast implementation, traversal and paid value repair; private captures and source-specific Q/K sensitivity diagnostics.

Additional comparator: [huang2026comixkv](../papers/2026-huang-comixkv.md) — Online range-based sensitivity and byte-budgeted cache widths; observed-window bound is distinct from future-block planning.

Additional comparator: [du2026bitdecoding](../papers/2026-du-bitdecoding-fp4.md) — Prepared key/threshold parameters combine with live probability and key-scale decisions; dual query products and native FP4 costs remain explicit.

Additional comparator: [gupta2026scalesearch](../papers/2026-gupta-scale-search.md) — Current-block FP8 scale-code search minimizes reconstruction MSE; candidate costs and complete attention integration remain explicit.

Additional comparator: [song2026zenattention](../papers/2026-song-zenattention.md) — Write-once FP4 records, live bias statistics and age-based eight-bit tiers for compute-heavy streaming video attention.

Additional comparator: [li2026vcattention](../papers/2026-li-vc-attention.md) — Online value grouping, block-mean restoration and quantized-mass normalization; permutation legality and preprocessing remain costs.

Additional comparator: [xia2025sdqllm](../papers/2025-xia-sdq-llm.md) — Prepared oversampled weights require live activation expansion; recurrence and physical costs need separate checks.

Additional comparator: [doshi2010functional](../papers/2010-doshi-functional-compression.md) — Established function-preserving coding foundation; distinguish asymptotic rates from fixed-width hardware contracts.

Additional comparator: [parger2022deltacnn](../papers/2022-parger-deltacnn.md) — Sparse incremental inference already addresses state, masks and floating-point drift with periodic resets.

Additional comparator: [gao2025modiff](../papers/2025-gao-modulated-diffusion.md) — Compensated temporal quantization with two retained states; finite arithmetic and cache costs remain explicit.

Additional comparator: [ViM-Q](../papers/2026-lyu-vim-q.md) — Token/tile buffering, scale FIFOs and a LUT-based linear engine; precision support differs from autonomous policy selection.

Additional comparator: [Li et al.](../papers/2025-li-unified-input-winograd.md) — Configured operand reuse and buffering.

Additional comparator: [SystolicAttention](../papers/2025-lin-systolicattention.md) — Fused array-native attention avoids matrix/vector exchanges; its RTL, synthesis and CUDA numerical checks have distinct scopes.

Additional comparator: [Bélády replacement analysis](../papers/1966-belady-replacement.md) — Known future-reference bounds strengthen fixed-loop operand-residency baselines.

Additional comparator: [Linearly Compressed Pages](../papers/2013-pekhimenko-lcp.md) — Fixed slots, exception pools, cached metadata and overflow handling are established memory-system mechanisms.

Additional technical disclosures: [lossless hardware compression](../papers/2025-subramanian-lossless-hardware-compression.md) and [partial-sum compression](../papers/2024-li-partial-sum-compression.md). Treat these as technical prior art, not measured implementations.

Additional comparator: [ZFPe](../papers/2022-lim-zfpe.md) — FPGA activation compression and burst arbitration.

Additional comparator: [Efficient Quantization Training with Stochastic Rounding via Structured Subspace Randomness](../papers/2026-wang-s3r.md) — Training shares per-token thresholds and corrects realized mean error; RNG/VPU costs and induced covariance matter.

Additional comparator: [NITI: Training Integer Neural Networks Using Integer-only Arithmetic](../papers/2022-wang-niti.md) — Integer training uses dynamic shifts and input-bit pseudo-stochastic rounding; changing-input histograms do not prove conditional independence.

Additional comparator: [AWS Neuron: fused AdaLN, gated residual and FP8 quantization](../papers/2026-aws-adaln-quant.md) — Trainium fused gated residual/norm and live row FP8 packing; separate BF16 residual and explicit scale tail.

Reviewed: **2026-11-14**. Initial targeted review of primary papers and official
documentation. TPU is the central production reference; Trainium2, Blackwell
SM100, and Gemmini provide bounded comparisons. This is not an exhaustive
survey of current products or a ranking of accelerator efficiency.

## Scope

Follow tensors through device memory, local operand storage, finite matrix
operations, partial sums, result storage, vector operations, and writeback.
[Topic 02](02-matrix-multiplier-architectures.md) compares multiplier designs;
this topic examines the surrounding execution system. Convolution lowering
and inter-operator fusion remain in [03](03-im2col-and-convolution-mapping.md)
and [11](11-operator-fusion-and-streaming.md).

## Evidence and architectural comparison

| Reference | Documented organization | Consequence for matrix execution |
|---|---|---|
| [TPU v1](../papers/2017-jouppi-tpu.md), [TPUv4i](../papers/2021-jouppi-tpuv4i.md) | Historical production inference systems | Anchor generation-specific workload and utilization comparisons. |
| [TPU v4](../papers/2023-jouppi-tpu-v4.md) | Per TensorCore: four 128x128 MXUs and 16 MiB VMEM; two TensorCores share 128 MiB CMEM | Local and shared storage are distinct; extra matrix throughput does not remove memory constraints. |
| [Current TPU documentation](../papers/2026-google-tpu-architecture.md) | Matrix, vector, and scalar units; generation-dependent MXUs and memory hierarchy | Keep per-core/chip units and supported formats explicit. |
| [Pallas TPU](../papers/2026-jax-tpu-pipelining.md) | HBM/SRAM transfers, semaphores, persistent scratch, multiple buffering | Allocation and overlap constrain usable working space. |
| [Trainium2](../papers/2026-aws-trainium2-architecture.md) | Per NeuronCore-v3: 28 MiB SBUF, 2 MiB PSUM; distinct transfer paths | Operand and partial-sum storage impose different constraints. |
| [Blackwell SM100](../papers/2026-nvidia-blackwell-tensor-memory.md) | TMEM accumulators, register epilogues, shared-memory staging | Result handling competes with operand-pipeline resources. |
| [Gemmini](../papers/2021-genc-gemmini.md) | Configurable scratchpads, accumulator memory, DMA, and system integration | An inspectable reference for separating array and system effects. |

The comparison is qualitative. Buffer names do not imply equivalent placement,
port counts, bandwidth, or accessibility. Shared memory and dedicated result
memory need not be interchangeable. TPU v4's optical interconnect is not a
photonic matrix multiplier.

## Capacity, bandwidth, and finite operations

The following are analytical bookkeeping requirements, not measured results.
For a conventional blocked GEMM with resident A[M,K], B[K,N], and C[M,N],
a first payload estimate in bytes is:

```text
B_A = M*K*bytes_A
B_B = K*N*bytes_B
B_C = M*N*bytes_accumulator
```

Apply each term to the memory that actually holds it. Add pipeline copies,
scales, metadata, alignment, live residuals, and statistics scratch. A wide
accumulator can dominate result storage even when inputs use fewer bits.
Streaming or retaining a stationary operand changes the residency assumption.

Capacity only establishes whether a mapping can fit. Sustained execution also
depends on banking, bytes per cycle, DMA transaction shape, load overlap,
array fill/drain, and output evacuation. Distinguish physical PE dimensions,
instruction tile limits, and software blocking: Trainium2's double-FP8 mode
is a concrete example of different logical and physical dimensions.

## Matrix outputs are inputs to vector computation

The published TPU and SM100 paths demonstrate that matrix results feed other
compute units. The following numerical implications are deductions:

- For affine activation quantization, a code q represents `x_hat = s*(q-z)`.
  A consumer must receive this interpretation or a mathematically equivalent
  implementation; treating the code as the original floating-point value is wrong.
- Dequantization restores units, not information lost through rounding or clipping.
  Vector operations therefore consume an approximation of the original result.
- Partial products from differently scaled K groups require valid scale alignment
  before addition. Wider accumulation does not automatically resolve that issue.
- Softmax, normalization, and residual addition impose their own range, reduction,
  and scale requirements. Moving a scale across an operation needs justification.
- Lossless packing changes layout without necessarily changing values. Arithmetic
  quantization changes values; separate these effects in a representation contract.
- In-place conversion of shared storage affects other consumers. A separate copy
  preserves their input but consumes capacity, transfers, and synchronization.

An appropriate tensor contract records format, layout, scale/zero point, grouping,
ownership, and completion state at every producer-consumer boundary.

## Where runtime statistics and conversion can be placed

Compare collection during transfer, in local operand storage, during result
production, or in vector processing. These placements observe different values
and save different transfers. Conversion after an uncompressed transfer cannot
retroactively reduce its bytes. A maximum over an entire group is available
only after that group has been observed; buffering, replay, or prediction must
be accounted for. Dedicated collection logic and a vector-unit reduction also
have different resource costs. These are architectural constraints, not evidence
of a new adaptation algorithm.

## Search record and limitations

Web search on **2026-11-14** covered official TPU architecture/generation pages,
Pallas memory and pipelining, Trainium NKI architecture, Blackwell accumulator
transport, and the original TPU v4 paper. Five new canonical source notes
record focused reading; earlier TPU and Gemmini notes are reused.

Living documentation is dated by access; AWS and CUTLASS links pin documentation
versions. The Google/JAX notes flag inconsistent format or MAC-count reporting
instead of silently combining it into a specification. Neither marketing peak
rates nor training-system results establish inference joules per task.

Coverage is bounded to documented mechanisms, not every available generation.
No inference experiment, kernel implementation, simulator change, or new PhD
novelty claim is part of this review.

## Sparse execution and retained history

Supplement reviewed **2026-11-22**. [Phantom](../papers/2026-fu-phantom.md)
stages history in a shared global-buffer partition with bulk DRAM backing;
[DiSC](../papers/2026-yoon-disc.md) uses bank distribution for hybrid execution.
[Activation Concentration](../papers/2026-yang-activation-concentration.md)
evaluates a GDDR6-based layout. Transfer none of their external-memory savings
to an entirely on-chip transfer without rebuilding the action/capacity model.
A cache partition can avoid dedicated area while still consuming capacity.

## Approximation can change memory requests

Supplement reviewed **2026-11-22**. [DIP](../papers/2025-federici-dip.md)
already changes pruning choices using weight residency. Its storage-bound
setting differs from dense compute, without invalidating that policy overlap.
[Chipmunk](../papers/2025-silveria-chipmunk.md) couples shared masks and packing
to activation histories; retain all corresponding capacity and transfer costs.

## Physical-call accounting has prepared-weight precedents

Supplement reviewed **2026-11-22**. [Adaptive Tiling](../papers/2018-kung-adaptive-tiling.md)
reduces fixed-array calls through prepared sparse filter organization. Compare
its grouping/metadata assumptions before transferring the mechanism to live
activation decisions or attributing all logical sparsity to fewer calls.

## Lowering and encoded on-chip activation storage

Supplement reviewed **2026-11-23**. [CompAct](../papers/2019-zhang-compact.md)
links row-major convolution scheduling, local compression and buffer sleep.
[LMAI2C](../papers/2025-li-lmai2c.md) reduces DDR reads with more BRAM activity;
that DDR-based saving cannot be assigned to an already on-chip-resident tensor.
The [CNN-LSTM ASIC](../papers/2026-chen-sleep-dynamic-quantization.md) combines
channel packing, reusable dataflow and live range observation for selected
layers. Track activation storage, feeder delivery and accumulator traffic as
different boundaries rather than counting one saved byte several times.

## Partial sums at the precision-dependent output boundary

Supplement reviewed **2026-11-23**. [DynaCore](../papers/2026-guo-dynacore.md)
retains the output count when low precision increases K throughput, and defines
how split-K sums leave the array. Count output vectors separately from SRAM
writes: a register-forwarded sum and a result-buffer round trip are different
schedules. Fewer K partitions alone does not establish the saved memory actions.

## Implemented convolution-transform pipelines

Reviewed **2026-11-24**. [NVDLA v1](../papers/2026-nvidia-nvdla-winograd.md)
is an official buffered-pipeline baseline. [Tap-wise Winograd](../papers/2022-andri-tap-wise-winograd.md)
and [Hattink et al.](../papers/2020-hattink-winograd-memories.md) provide detailed
transform, storage and reduction comparators. Count every affected boundary;
reduced multiplication count does not establish lower total energy.

## Specialized matrix cores and surrounding work

The [hybrid Winograd/CIM manuscript](../papers/2025-guo-winograd-hybrid-cim.md)
is an additional implemented transform/accumulation comparator. Its circuits
and memory configuration are distinct; inspect boundary-specific costs rather
than transplanting a TOPS/W headline. Reviewed **2026-11-24**.


## Photonic execution across digital memory boundaries

Supplement reviewed **2026-11-30**. [Lightening-Transformer](../papers/2024-zhu-lightening-transformer.md)
describes SRAM subdivision, clock-domain buffering, shared optical operands
and output-stationary analog accumulation. Its simulated memory/converter
configuration is not a bandwidth specification for another accelerator.
Compare weight reconfiguration amortization, sustainable local delivery and
post-core reduction as well as core frequency; FIFO capacity alone cannot
remove a persistent producer/consumer rate mismatch.


## Frame/channel reuse, 2026-11-30

[Biookaghazadeh et al.](../papers/2021-biookaghazadeh-multi-fpga.md) compare
frame-major and output-channel-major3D mappings and split weights that exceed
local storage. The comparator includes partial-output writeback; external
FPGA memory and its measured ratios do not specify an on-chip-memory design.


## Causal video-VAE state, 2026-11-30

[Wan, Section4.1.3](../papers/2025-wan-team-video.md) retains historical feature
frames for chunked causal convolution. These lifetimes and boundary cases
belong in the activation-memory schedule; cached frames cannot be treated as
free capacity. [LTX-Video](../papers/2024-hacohen-ltx-video.md) additionally
requires respecting the actual decoder's timestep/noise contract.

## Lossless compression after numerical quantization

Supplement reviewed **2026-11-30**. [Atalanta](../papers/2024-delmas-atalanta.md)
compresses already quantized tensor values with profiled symbol tables. It
supplies a strong comparison for compressed transfers without changing the
chosen numeric values. Count codec logic, stream/chunk access and table
preparation. Its modeled off-die savings cannot be copied onto a different
on-chip memory hierarchy.

## Cache allocation versus alias retention

Reviewed **2026-12-01**. A [pinned streaming VAE source](../papers/2026-nvidia-cosmos-wan-cache.md) distinguishes independent small cache allocations from views retaining larger backing storage. Account for both lifetime and format when estimating memory.

Reviewed **2026-12-01**. [Chiplet aware adaptable quantization](../papers/2024-sheikh-chiplet-adaptable-quantization.md): Producer-side previous-statistic quantization is existing hardware disclosure. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-01**. [Asymmetric quantization of multiple-and-accumulate operations in deep learning processing](../papers/2019-lin-asymmetric-mac.md): Hardware asymmetric MAC and explicit Winograd offset correction precede a new range selector. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-02**. [Pan, Tuzi and Gope: quantized Winograd disclosure](../papers/2026-pan-quantized-winograd-patent.md) separates prepared transform scales from live activation ranges and matches arithmetic dimensions to integer instructions.


## Exploiting data encoding and reordering for low-power streaming in systolic arrays — 2026-12-02

[Canonical review](../papers/2023-peltekis-encoding-reordering.md). Runtime encoding/gating plus offline switching-aware weight reordering; publisher excerpts only. Separate the inspected mechanism, original evaluation scope and any proposed transfer to another datapath.


## Sparse Winograd Convolutional neural networks on small-scale systolic arrays — 2026-12-02

[Canonical review](../papers/2018-shi-sparse-small-systolic-winograd.md). Sparse Winograd, recursive memory layout and small-array co-design; fixed-model FPGA scope. Separate the inspected mechanism, original evaluation scope and any proposed transfer to another datapath.


## MaskPE: One Mask, Two Roles: Weight Placement and MAC Gating in Systolic Arrays — 2026-12-02

[Canonical review](../papers/2026-shih-maskpe.md). Position-preserving compressed weights and shared bitmap gating with RTL and bounded energy scope. Separate the inspected mechanism, original evaluation scope and any proposed transfer to another datapath.

## Paired-input runtime control

[Coffee](../papers/2026-chen-coffee-elastic-precision.md): calibrated online estimation and selection.

- [`ware2024winogradconversion`](../papers/2024-ware-winograd-conversion-pipeline.md): Hardware exponent search and buffered integer Winograd conversion.

- [`mcquillan2022bufferaddress`](../papers/2022-mcquillan-convolution-buffer-addressing.md): Kernel-dependent bank rotation, packed-word formats and layer control are existing disclosure.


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


## Approximate normalization providers — 2026-12-03

[Kang and Wang (2026)](../papers/2026-kang-softmax-rmsnorm.md): see the canonical review.

- [A Block Minifloat Representation for Training Deep Neural Networks](../papers/2021-fox-block-minifloat.md): see the canonical review and its comparison limits (reviewed2026-12-04).

- [SplitZip: Ultra Fast Lossless KV Compression for Disaggregated LLM Serving](../papers/2026-guo-splitzip.md): see the canonical review and its comparison limits (reviewed2026-12-04).

- [PlaneZip: Lossless Bit-Plane Compression of Training Activations Offloaded over PCIe](../papers/2026-gu-planezip.md): see the canonical review and its comparison limits (reviewed2026-12-04).

- [Base-Delta-Immediate compression](../papers/2012-pekhimenko-bdi.md): base-relative coding and reconstruction latency are established; see the canonical review (2026-12-04).


## Storage versus computation types — 2026-12-04

[Zac](../papers/2019-xiao-zac.md): see the canonical review for established representation-conversion optimization and its runtime-control comparison boundary.


## Nested integer representations — 2026-12-04

[NestQuant](../papers/2025-xie-nestquant.md): see the canonical review for weight nesting, residual-bit precedent and the activation-control comparison boundary.


## Matched pruning/quantization comparison — 2026-12-04

[Kuzmin et al.](../papers/2023-kuzmin-pruning-vs-quantization.md): see the canonical review for the error/compression comparison and limits of transferring weight results to live activation control.

[WACT](../papers/2026-lee-wact.md): see the canonical review for calibration, runtime guard and evaluation boundaries.

[ComPIM](../papers/2026-lee-compim.md): see the canonical review for compressed-domain placement and reader limits.

- [`seo2024versa`](../papers/2024-seo-versa.md): Intermediate output paths and buffered subarrays support sparse/dense execution, with condensed weights and software output restoration. Charge preparation, buffering and partial accumulation.

- [`sanchezflores2024systolicenergy`](../papers/2024-sanchez-flores-systolic-energy.md): FP16/INT16 FPGA comparison with CPU quantization, selectable partial-sum narrowing and explicit PMBus measurement. Arithmetic type, storage width and current-range control are distinct.

- Refreshed 2026-12-04: [NVDLA CMAC/CACC](../papers/2026-nvidia-nvdla-winograd.md) places Winograd inverse post-additions before buffered accumulation. Assembly-SRAM feedback, prefetch and backpressure are strong output-lifetime baselines; not every coordinate requires a separate spill.

[hotfilter2023sparseblox](../papers/2023-hotfilter-sparse-blox.md): Prepared thresholds, live block pruning and sparse-address cache at the producer. Reading scope and limits are in the canonical review.

[tai2023jointactivation](../papers/2023-tai-joint-activation-compression.md): Joint activation dimension/precision search; dynamic branches change during training. Reading scope and limits are in the canonical review.

[gao2023dpacs](../papers/2023-gao-dpacs.md): Hardware-aware live pruning and sparse dataflow; abstract-level review, not a cheap-controller implementation proof. Access and transfer limits are in the canonical review.

[batcher1968sorting](../papers/1968-batcher-sorting-networks.md): Static comparator networks for bounded statistics ordering; compare width, routing and state, not only node count. See the canonical review for reading scope and transfer limits.

[yang2019dasnet](../papers/2019-yang-dasnet.md): Energy-ranked live activation masks and quantized deployment are existing mechanisms; rate preparation, finetuning, matrix-axis and ranking costs remain explicit.

[inayat2021cpafactored](../papers/2021-inayat-cpa-gemmini.md): Factored carry/rounding logic trades PE arithmetic against doubled carry-save state and migration registers. Scope/assumptions are in the canonical review.

[wang2026mfsa](../papers/2026-wang-mfsa.md): Shared multi-format dot-product PEs and live block-scale rebasing; separate arithmetic support from autonomous statistics/policy. Scope/assumptions are in the canonical review.

[solimine2026precisionmemory](../papers/2026-solimine-precision-memory.md): Precision-dependent bandwidth, packing and SRAM skew layout can change the ranking of compute-array architectures. Scope/assumptions are in the canonical review.

[StyleGAN2](../papers/2020-karras-stylegan2.md): Moving input-dependent channel gains between activations and weights is established and implemented; current integer weight recoding, context reuse and programming require a separate comparison (reviewed2026-12-04).

[Application Aware Tuning of Reconfigurable Multi-Layer Perceptron Architectures](../papers/2018-sanaullah-mlp-tuning.md): Existing streaming maximum search, deferred requantization and coupled buffer/interface costs. Reading scope and transfer limits are in the canonical review (2026-12-05).

[M2XFP: A Metadata-Augmented Microscaling Data Format for Efficient Low-bit Quantization](../papers/2026-hu-m2xfp.md): Online activation refinement, packed metadata and explicit systolic decoder/PE/encoder support. Reading scope and transfer limits are in the canonical review (2026-12-05).

[Sigmoid-Weighted Linear Units for Neural Network Function Approximation in Reinforcement Learning](../papers/2017-elfwing-silu.md): Primary SiLU definition for source-range reasoning; distinguish ideal nonlinearities from gated products and hardware approximations. Scope and inspected sections are recorded in the canonical review (2026-12-05).

- Refreshed 2026-12-05: [WiFlow: A Precision-Scalable DNN Training Accelerator Through Winograd Algorithm and Dataflow Co-Design](../papers/2026-wang-wiflow.md). Abstract-only training comparator for precision-scalable Winograd, channel augmentation and hierarchical reuse; detailed live policy unread.

- [Win-CIM processor-offload boundary](../papers/2026-xiao-win-cim.md), primary
  indexed section excerpts refreshed2026-12-08: processor preprocessing and
  reconstruction, CPU-managed coprocessor and DMA over256-bit AXI. Charge
  transforms and delivery separately from multiplication efficiency; complete
  scheduling, instruction fields and live quantization rules remain unread.

- Refreshed 2026-12-05: [A high-energy-efficiency object detection accelerator based on the winograd algorithm and deep configurable row cache](../papers/2026-xue-winograd-row-cache.md). Publisher snippets: configurable Winograd row buffers and layer-dependent reuse with INT8; exact runtime range/precision policy unread.

- Refreshed 2026-12-05: [A Winograd-Convolution-Based Accelerator on FPGA for Real-time Object Detection with Effective On-chip Buffer Access Patterns](../papers/2025-lee-winograd-buffer.md). Institutional abstract: stride-two Winograd/tile access and PTQ; compare inter-layer layout costs, not just multiplication counts.

[Bell–Garland sparse vector kernels](../papers/2008-bell-garland-spmv.md): ELL/HYB padding and gather costs are established; transfer limits are explicit (2026-12-05).

- Refreshed2026-12-05: [`guo2025winogradcim`](../papers/2025-guo-winograd-hybrid-cim.md): Prepared weight reuse and pre/inner/post-macro cost boundaries; verify original power figures before transferring them.


- [NVIDIA TMA im2col](../papers/2026-nvidia-tma-im2col.md) provides descriptor-driven
  gathering; match its layout and transfer constraints before comparison.

- [QUICK: Quantization-aware Interleaving and Conflict-free Kernel for efficient LLM inference](../papers/2024-kim-quick.md): Offline weight interleaving avoids dequantized shared-memory writeback; compare dynamic activation writer costs separately.

- [OCP Microscaling Formats (MX) Specification, Version 1.0](../papers/2023-ocp-microscaling-specification.md): MX numeric semantics leave physical scale placement and detailed scale-selection algorithms open; separate scale planes are a required comparator.

- [CUTLASS block-scaled scale layout](../papers/2026-nvidia-cutlass-scale-layout.md): Existing quantizer-produced swizzled scale storage with explicit padding; distinguish producer obligations from API tags and target banking.

- [Hattink2020 source retention](../papers/2020-hattink-winograd-memories.md): all-input row residency and pre/post-inverse summation are existing controls; charge rereads or output state in stripe comparisons (refreshed2026-12-06).

Additional comparator: [ISTS](../papers/2026-wang-ists.md).


## LUT preparation and live correction boundary — 2026-12-06

[T-MAC](../papers/2024-wei-t-mac.md) and
[LUT-GEMM](../papers/2024-park-lut-gemm.md) construct activation-dependent
subset tables online. Compare their preparation, memory and reduction costs
with demanded carry-result reuse; a lookup identity is not a new contribution.


## Token-wise adaptive hardware comparator — 2026-12-06

See [LightNobel](../papers/2025-han-lightnobel.md) for preparation/runtime boundaries.
## Configurable arithmetic and memory widths — 2026-12-06

[Bit Fusion](../papers/2018-sharma-bit-fusion.md) explicitly trades bit-level
composition against storage access width and shift-add costs.

[Sparse/outlier hardware disclosure](../papers/2024-shafiee-sparse-outlier-hardware-disclosure.md) makes excess-outlier buffering, metadata selection and correction service explicit.

[QUQ](../papers/2024-geng-quadruplet-uniform-quantization.md) is a fixed-length
piecewise-format comparator with explicit decoder/product-shift support. Its
calibrated range parameters differ from an autonomous current-row controller.

[FlexiQ](../papers/2026-kim-flexiq.md) combines prepared channel/layout choices
with live workload-driven precision ratios and optional online bit extraction.
Separate those runtime mechanisms from autonomous current-row selection.


## Joint retention and recomputation comparator — 2026-12-06

See [LoopTree](../papers/2024-gilbert-looptree.md). Treat live numeric policies
and finite-bank service as explicit additional obligations.


## Padding as a same-precision layout control — 2026-12-06

See [CUDA shared-memory padding](../papers/2026-nvidia-shared-memory-padding.md).
Separate layout-induced conflict changes from numeric-format effects.

- Reviewed2026-12-06: [Colbert2023](../papers/2023-colbert-upsampling-thesis.md), Sections6.4.2/6.5.1. Established unexpanded-source/resize-folding comparator; perfect-overlap GPU cost assumptions do not establish finite-array service or energy.

- Hardware monitoring comparator: [Padaki2014](../papers/2014-padaki-hardware-range-monitor.md), reviewed2026-12-06.

Additional comparator: [koo2024opal](../papers/2024-koo-opal.md).

Additional comparator: [chen2025oalama](../papers/2025-chen-oa-lama.md).

[LT-OAQ](../papers/2025-xu-ltoaq.md) combines learned thresholds, online outlier coding and systolic PE fusion; compare training policy and live hardware separately.

- [`habi2020hmq`](../papers/2020-habi-hmq.md): Learned power-of-two thresholds and memory-constrained activation bit widths; distinguish live range selection.

- [`rouhani2023microexponents`](../papers/2023-rouhani-shared-microexponents.md): Hardware-selected two-level exponents and modified dot reductions; calibration-free casting already exists.

- [`amd2026twolevel`](../papers/2026-amd-quark-two-level.md): Documented live block/pair exponent selection and explicit metadata; software emulation is not native integer-array support.

- [FPGA QFlash](../papers/2026-lou-qflash-fpga.md): prepared quantization and live softmax state in fused HLS engines; distinct from the GPU QFlash current-scale implementation.

- [`xie2025amove`](../papers/2025-xie-amove.md): Online cluster scales; coupled dequantization.

- [ATRQ](../papers/2025-cai-atrq.md): Embedded mixed-range records, split outlier PE and accumulator comparator; screened abstract, exact policy/format pending.

- [Deltoris](../papers/2026-liu-deltoris.md): Temporal bit-sparse execution with cached-state and verification traffic; operator semantics and memory costs remain explicit.

- [MHDiff](../papers/2025-qi-mhdiff.md): Spatial precision/packing and reconstruction traffic comparator; official description only, full method pending.

- [MCBP](../papers/2025-wang-mcbp.md): CAM pattern matching, shared intermediate sums and execution-aligned compressed storage are established hardware mechanisms; group and reconstruction costs remain explicit.

- [CoDR](../papers/2021-khadem-codr.md): combined weight reuse with stationary inputs/outputs; prepared encoding and metadata costs distinguish it from live activation-range control.

- Reviewed2026-12-07: [park2020winogradzeroskip](../papers/2020-park-winograd-zero-skip-disclosure.md): Winograd zero-density control with explicit accumulator-write costs.

- Reviewed2026-12-07: [zhang2020multimodeconv](../papers/2020-zhang-multimode-convolution-disclosure.md): Producer-side statistics select sparse direct convolution or Winograd.

- Reviewed2026-12-07: [wang2026spqt](../papers/2026-wang-spqt.md): SpQt jointly changes quantized layout, sparse GEMV and producer detection.

- [SSDi8](../papers/2026-kim-ssdi8.md): persistent integer dataflow with prepared mean correction; online statistics and physical costs remain separate.

- [QUINN](../papers/2026-petrolo-quinn.md): DMA-managed near-memory dataflows, partial-output spills and measured traffic; operator/cold-cache limits remain explicit.

- [Wino Vidi Vici](../papers/2024-mori-wino-vidi-vici.md), refreshed 2026-12-08 through the accepted manuscript: Supplement S2 explicitly packs conjugate bases; include derived-code, scale and scheduling costs separately.

- Additional repetition comparator: [hegde2018ucnn](../papers/2018-hegde-ucnn.md) — Repeated-weight factorization, prepared indirection and paid dataflow/width costs; focused primary reading.

- Additional repetition comparator: [park2022rare](../papers/2022-park-rare-computing.md) — Live activation/weight repetition detection; institutional abstract and metadata, full mechanism unread.

- Additional repetition comparator: [medina2025sirena](../papers/2025-medina-sirena.md) — Nibble-level repetition and sparsity hardware; publisher abstract/snippets, full implementation unread.

- Complex-hardware comparator: [lee2023paq](../papers/2023-lee-polar-form-aware-quantization.md) — Polar-aware representation, accelerator support and complex-layer scheduling; institutional abstract only, detailed encoding/circuit unread.

- Further complex-hardware comparator: [lee2025cvmax](../papers/2025-lee-cvmax.md) — Polar shift quantization and dedicated acceleration; publisher abstract only, not a verified live Cartesian range controller.

- Complex-layout comparator: [vanzee2020onem](../papers/2020-vanzee-induced-complex-packing.md) — Implementing High-Performance Complex Matrix Multiplication via the 1M Method; see canonical review for accessed sections and comparison limits.

- Complex-layout comparator: [yi2025halo](../papers/2025-yi-halo-complex-systolic.md) — HALO: Hybrid Systolic Arrays via Logical Partitioning for Acceleration of Complex-Valued Neural Networks; see canonical review for accessed sections and comparison limits.

Additional switching comparator: [Layer-wise Weight Selection for Power-Efficient Neural Network Acceleration](../papers/2025-fang-layerwise-weight-energy.md) — Layer-specific activation/partial-sum switching model and prepared weight restrictions; simulated layer scope.

- Gating baseline clarification: [langhammer2024gateswitching](../papers/2024-langhammer-sparse-gate-switching.md) discloses held multiplier inputs during zero bypass and delayed pipeline control; count retained operands and accumulation separately.

- Retention/order comparison refreshed2026-12-08: [zhang2025integerfpaccum](../papers/2025-zhang-integer-fp-accumulation.md), Figures30–32, explicitly includes resident accumulation and cache-access reductions. Its deferred final rounding must not be equated to an arbitrary original FP32 addition order.

- Reviewed2026-12-09: [janedula2019inlinewinograd](../papers/2019-janedula-inline-winograd-weights.md)
  discloses compact prepared-weight storage and expansion near the compute
  units. Compare backing fetches, local materialization and matrix programming
  as distinct events; compact storage alone does not remove expanded core loads.

- [Quant-PIM](../papers/2021-lee-quant-pim.md): precision-dependent memory I/O gating requires explicit interface support; host-supplied layer widths.
- [SIMD-CP](../papers/2026-kaneko-simd-cp.md): tagged loads couple memory representation to dot-product packing; complete encoder and scheduling sections remain unread.

- [Stochastic versus deterministic cost](../papers/2015-manohar-stochastic-deterministic-cost.md): Matched accuracy/reliability comparison includes representation and communication.

- [vLLM-Omni diffusion batching](../papers/2026-vllm-omni-diffusion-batching.md): Pinned execution/admission documentation; batch compatibility and persistent request state are existing mechanisms.

- [SGLang H3 AdaLN cache](../papers/2026-sglang-h3-adaln-plan-cache.md): Pinned schedule-plan preparation reuses a weight pass while preserving per-plan GEMM shape; bounded cache and invalidation are explicit.

- [Arithmetic Packing on Wide Integer Datapaths in DSP Primitives of Modern FPGA Devices](../papers/2026-borntraeger-arithmetic-packing.md): Signed DSP packing, paid spill tracking and convolution input generation; fixed array ports remain a separate constraint.

- [Data Locality Optimization of Depthwise Separable Convolutions for CNN Inference Accelerators](../papers/2019-wu-depthwise-locality.md): Pointwise/depthwise fusion with partial sums and explicit current/future buffer reservations.

- [Fusing Depthwise and Pointwise Convolutions for Efficient Inference on GPUs](../papers/2024-qararyah-fuseplanner.md): Fusion cost model includes communication, overlap and recomputation; precision-dependent fit is already considered.

- [Ecco](../papers/2025-cheng-ecco.md): codec placement in the GPU hierarchy, fixed compressed blocks and embedded activation metadata; physical codec costs are explicit.

- [Enabling Long FFT Convolutions on Memory-Constrained FPGAs via Chunking](../papers/2025-wang-chunked-fft-fpga.md): Bounded FFT chunks with host overlap-add; chunk-pair work and prepared-filter controls remain necessary.

- [`wu2026namsi`](../papers/2026-wu-namsi.md): Static operator formats and synthesized MAC circuits share an accuracy/cost search loop.

- [SiftMax](../papers/2026-zeng-siftmax.md): Selective refinement with separately stored codes; see the reviewed bound and ranking scope.

- [SPEAR](../papers/2026-liu-spear.md): Input-adaptive compensation, prepared placement and phase-aware execution; not a free pre-projection skip certificate.

- [Quant Experts](../papers/2026-jia-quant-experts.md): Residual-weighted live routing; distinguish expert selection from certified omission and analytical hardware estimates.

- [AquaPIC](../papers/2026-anonymous-aquapic.md): Input-wise correction prefetching lead; abstract-only screen with primary-access limitation.

- [`hong1981pebble`](../papers/1981-hong-kung-pebble.md): Established general apparatus; preserve its model assumptions before claiming a new unification.

- [`jain2020checkmate`](../papers/2020-jain-checkmate.md): Established general apparatus; preserve its model assumptions before claiming a new unification.

- [`garg2026querysketch`](../papers/2026-garg-query-with-sketch.md): An existing apparatus for retained sketches, adaptive input probes and systematic data-structure lower bounds.

- [`stuijk2011sadf`](../papers/2011-stuijk-scenario-aware-dataflow.md): Existing scenario-dependent execution and resource model; numerical admissibility and paid observation require explicit transfer checks.

- [`charpenay2024sideinformation`](../papers/2024-charpenay-side-information-design.md): Established side-information/function-coding model; separate information rate from causal availability and hardware acquisition cost.

- [`basu2020functionalepsilon`](../papers/2020-basu-functional-epsilon-entropy.md): Consumer-aware approximate compression already has a characteristic-hypergraph model; distinguish asymptotic coding from fixed runtime state.

- [`basu2022hypergraph`](../papers/2022-basu-hypergraph-functional-coding.md): Overlapping maximal hyperedges and successive refinement are established; rates alone do not price physical recovery.

Additional comparator: [desappan2021dynamicquantization](../papers/2021-desappan-dynamic-quantization.md) — Early range prediction and moving-average updates already target wide-buffer traffic; completed-current-group exactness is a different obligation.

- [`ballard2011minimizing`](../papers/2011-ballard-minimizing-communication.md): Classical projection/segment bounds; distinguish resident tile capacity from complete communication.

- [`papp2025partialpebble`](../papers/2025-papp-partial-computations-pebble.md): Partial reductions already change the I/O model; edge partitions replace unsupported vertex-partition reasoning.

- [`chen2022convolutionbounds`](../papers/2022-chen-convolution-communication-bounds.md): Mixed-width convolution communication bounds and shared-input/separate-accumulator mapping already exist.

- [`dinh2023mappers`](../papers/2023-dinh-tensor-mappers-lower-bounds.md): Existing tensor communication/mapping program, with an explicit precision-dependent restriction on partial-sum storage.

- [`chowdhury2020tcumodel`](../papers/2020-chowdhury-tcu-model.md): Existing native-matrix abstract machine and conditional I/O reduction; pinned version does not model finite numerical precision.

- [`benbasat2018approximatequery`](../papers/2018-ben-basat-approximate-query-processing.md): Existing approximate-rank state bounds; a native continuation reduction must preserve query and error conventions.

- [zhang2026certunda](../papers/2026-zhang-certunda.md): A denominator column observes the consumed probability representation; output-panel capacity and alternative vector reductions must be checked before transferring the mechanism.

- [`aws2026neuroncore2vector`](../papers/2026-aws-neuroncore-v2-vector.md): NeuronCore v2 has an explicit vector alternative and shared-memory serialization constraints.

- [Maddah-Ali and Niesen](../papers/2012-maddah-ali-niesen-coded-caching.md) and [Yu et al.](../papers/2016-yu-uncoded-prefetching.md) give the coded delivery and permutation bounds behind a comparison of full-vector replay with selective spilling.

## What is available after a late numerical choice?

[Wan et al.](../papers/2019-wan-correlated-files.md) represent
correlation by independent blocks shared among files. That comparison
requires an explicit decomposition of the responses.
[Garg et al.](../papers/2026-garg-query-with-sketch.md) allow an
early summary and adaptive probes. For an activation path, specify
which address each slot can serve, when the request can affect
that address and whether different numerical requests distinguish
the same input values.
