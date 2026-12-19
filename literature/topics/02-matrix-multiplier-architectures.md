# 02 — Systolic-array architectures and alternative matrix multipliers

[D-Legion](../papers/2026-abdelmaksoud-d-legion.md) combines precision,
spatial reduction and multicast; distinguish N expansion from K expansion.

[Bit Fusion](../papers/2018-sharma-bit-fusion.md) explicitly couples fusion
configuration, buffer-access widths, loop order and modeled memory costs.

[SnaPEA](../papers/2018-akhlaghi-snapea.md) uses per-kernel ordering and
indexed inputs; compare this delivery contract with a shared-LHS systolic array.

Additional comparator: [Photonic Ozaki/ABFT](../papers/2026-hirasawa-photonic-ozaki-abft.md) — Noise recovery with explicit reconstruction scope.

Additional comparator: [sakellariou2026rnsisa](../papers/2026-sakellariou-representation-adaptive-isa.md) — Prepared layer precision maps to gated residue subsets; ISA and auxiliary-unit costs are explicit.

- [FIGFLEX](../papers/2026-tahmasebi-figflex.md): reported mixed FP-INT
  precision-flexible hardware; abstract-only comparator, complete mapping and
  live activation-selection rules remain unreviewed.

Additional comparator: [Li et al.](../papers/2025-li-unified-input-winograd.md) — Reconfigurable Winograd array.

Additional comparator: [Cavoluche](../papers/2019-wang-cavoluche.md) — Publisher-abstract screen of weight-pattern preparation, live activation preprocessing and intermediate-product cache banks; detailed lifetime costs remain unverified.

Additional comparator: [Transitive Array](../papers/2025-guo-transitive-array.md) — Multiplication-free partial-sum reuse with live hardware scoreboards, prefix buffers and dependency-aware scheduling.

Additional comparator: [feinberg2018scientific](../papers/2018-feinberg-memristive-scientific.md) — Crossbar complement recovery, precision scheduling and modeled ADC limits; no digital-bus energy transfer.

Additional comparator: [li2020operandshamming](../papers/2020-li-operands-hamming.md) — Prepared channel ordering/clustering and HD-aware training; 8×8 input-stationary post-layout scope.

Additional comparator: [foreland2026streamattention](../papers/2026-foreland-streamattention.md) — Author-listed systolic attention workshop comparator; full method inaccessible and unread.

Additional comparator: [SystolicAttention](../papers/2025-lin-systolicattention.md) — Fused array-native attention avoids matrix/vector exchanges; its RTL, synthesis and CUDA numerical checks have distinct scopes.

[PLENA](../papers/2026-wu-plena.md) partitions its flattened array across
heads. Compare independent core inputs and outputs with the shared
dense issue and return interface used by block-diagonal head packs.

Additional comparator: [Multi-Level Packing](../papers/2023-zhao-multilevel-packing.md) — Array/head packing and memory-constrained stage partition are established hardware techniques.

Additional comparator: [BitSys](../papers/2026-liu-bitsys.md) — Runtime precision/channel configuration requires explicit accumulator and output-interface accounting.

Additional comparator: [The AetherFloat Family: Block-Scale-Free Quad-Radix Floating-Point Architectures for AI Accelerators](../papers/2026-morisaki-aetherfloat.md) — Preprint proposes custom formats and shared training RNG; deterministic inference and limited synthesis/QAT evidence require separate interpretation.

Reviewed: **2026-11-08**. Targeted primary-source review. Systolic arrays are
the central target; alternatives test the limits and portability of our ideas.
Seven new paper notes complement the shared evidence from topic 01.

For surrounding memory hierarchies, DMA, and matrix/vector producer-consumer
paths, see [topic 15](15-accelerator-memory-and-execution.md).

## Main finding

The useful comparison is not simply “systolic versus other.” Physical
connectivity, reduction organization, dataflow, arithmetic format, and
programmability are partly independent choices. Inner/outer-product scheduling
does not, by itself, specify a physical architecture.

[Kung](../papers/1982-kung-systolic-architectures.md) establishes the locality
rationale. [TPU](../papers/2017-jouppi-tpu.md) and
[Gemmini](../papers/2021-genc-gemmini.md) supply concrete systolic examples.
[Timeloop](../papers/2019-parashar-timeloop.md) separates architecture from mapping.

## Comparison relevant to this research

This table synthesizes architectural trade-offs; its qualitative assessments
are not measured rankings under identical implementation constraints.

| Organization | Potential advantage | Cost or limitation to investigate | Relevance to adaptive activations |
|---|---|---|---|
| Regular systolic forwarding | Local reuse and regular schedules | Shape mismatch, delivery limits, pipeline overhead | Preserve regular flow; charge for scales and exceptions |
| Parallel vector/dot-product units | Programmable decomposition and short-vector execution | Repeated operand delivery and reduction/storage costs | A portable reference/comparison backend |
| Specialized multiply–reduce pipeline | Explicit staged arithmetic and reduction | Fixed reduction shape and buffer requirements | Compare accumulation and conversion placement |
| Configurable distribution/reduction networks | More flexible partitioning and irregular work | Switches, wiring, control, and area | Can absorb irregular outlier/sparse paths at a cost |
| Sparse product/merge engines | Avoid work on absent entries | Index traversal, intermediate products, merging | Requires a compatible sparse representation and workload |

Evidence anchors: [DianNao](../papers/2014-chen-diannao.md) for staged reduction,
[MAERI](../papers/2018-kwon-maeri.md) and [SIGMA](../papers/2020-qin-sigma.md)
for flexible networks, [Flexagon](../papers/2023-munoz-martinez-flexagon.md)
for sparse traversal. These are overlapping design dimensions, not an exhaustive,
mutually exclusive taxonomy.

[Eyeriss v2](../papers/2019-chen-eyeriss-v2.md) adds a particularly useful lesson:
operand-delivery flexibility and arithmetic utilization must be assessed together.

## Fixed-size operations: what our model must represent

A logical multiplication A[M,K] B[K,N] exceeds the device operation in general.
Record per hardware mode:

- physical output dimensions R and C;
- supported reduction grouping and whether K streams or must be padded;
- operand, accumulator, and output formats;
- fill/drain and inter-block overlap rules;
- buffer capacity, banking, bandwidth, and supported reuse.

For a dense rectangular mapping that pads only M and N, the following
**derived spatial occupancy bound** is useful:

```text
U_spatial = M*N / ((ceil(M/R)*R) * (ceil(N/C)*C))
```

It excludes time, K behavior, sparsity, and communication. It is not total
utilization. A single long streaming reduction and many short independent
reductions can have different overhead even with equal useful MAC counts.

The current target uses a reduction block of 128 BF16 or 256 FP8 values,
with 128 output columns in both cases. The LHS interface carries 256 bytes
per cycle; each result transaction contains 128 FP32 scalars, with cadence
specified separately. M is streamed and is not another fixed array dimension.
Mode-dependent reduction capacity changes padding and delivery requirements;
its throughput/energy ratio must be established.

## Where adaptivity fits

**At loading:** statistics and conversion may share an operand-delivery path,
but complete-block statistics require access to the relevant values before use.
Charge for storage, a prepass, replay, or conservative prediction.

**Inside the array:** per-element precision or exceptions can conflict with a
regular mode shared across a tile. Examine whether an outlier path stalls,
replays, or runs independently.

**At reduction boundaries:** separately scaled K blocks require valid partial-sum
alignment. A scale common to a tile is not automatically common to every
reduction operand.

**Across operations:** an efficient mode for one layer may require expensive
repacking before the next. Include transitions in the full-network result.

These are research deductions from the hardware constraints, not proposed
contributions already validated by the cited papers.

## Comparisons worth carrying into portable experiments

1. Keep a regular dense systolic baseline and the same buffer/bandwidth budget.
2. Compare numerical policies with identical execution mapping first.
3. Then permit mapping or packing changes and attribute their additional benefit.
4. Add a flexible-reduction comparator only when the selected mechanism requires
   irregular work; include routing, metadata, and reduction costs.
5. Preserve complete-model quality and the energy accounting from topic 01.

[S2TA](../papers/2022-liu-s2ta.md) is relevant when structured work can retain
regularity; [TPUv4i](../papers/2021-jouppi-tpuv4i.md) illustrates that real
matrix engines operate inside a larger memory and control system.

## CUDA kernels as experimental execution

Supplement reviewed **2026-11-15**. [CUTLASS kernel documentation](../papers/2026-nvidia-cutlass-kernels.md)
provides programmable GPU building blocks. A fast GPU implementation can
support numerical experiments, while a target accelerator's tile and
accumulation contract still needs a separately declared model.

## Evidence limits and search record

Web searches on **2026-11-08** covered “Why Systolic Architectures,” “MAERI,”
“SIGMA sparse irregular GEMM,” “Gemmini full-stack,” “Eyeriss v2,” “DianNao,”
and “Flexagon.” Sources were original papers on author/university sites and
versioned arXiv records. Reading focused on datapaths, interconnects, mappings,
and evaluation boundaries; the scanned Kung source was inspected visually.

The alternative-architecture subset is deliberately bounded. SIGMA is primarily
training-oriented; Flexagon targets sparse-sparse multiplication. Their
mechanisms inform comparisons, while their headline results do not directly
establish inference-energy gains. Analog/in-memory and optical designs need a
separate scope decision before extending this comparison.

No experiment was run and no architecture or novelty claim was selected.

## Sparse packing and operand delivery comparisons

Supplement reviewed **2026-11-14**. [Column combining](../papers/2019-kung-column-combining.md)
packs prepared filters for systolic execution, with conflict pruning and
retraining. [Dual-side Sparse Tensor Core](../papers/2021-wang-dual-side-sparse-tensor-core.md)
uses bitmap operands and an outer-product primitive. They expose different
trade-offs in regularity, routing, and preparation.

[Compressing DMA](../papers/2018-rhu-compressing-dma.md) changes a transfer
path, not the array's issued computation. Include feeder and transfer costs
when comparing architectures. Systolic arrays remain central: these sources
supply packing precedents and alternative delivery/reduction comparisons,
not a reason to assume our array has their sparse capabilities.

## Encoding and gating within the same array

Supplement reviewed **2026-11-14**. [Peltekis et al.](../papers/2023-peltekis-systolic-bus-invert.md)
encode selected BF16 fields and gate zero-valued activation work.
[Bamberg et al.](../papers/2023-bamberg-neural-statistics-coding.md)
separate physical bit coding from integer and real-value interpretation.

These mechanisms can change energy without changing the matrix algorithm.
Place encoders/decoders at explicit boundaries and verify that arithmetic
receives the intended values. If arithmetic consumes an encoded representation
directly, its datapath and correction logic must implement that contract.

Zero gating and compaction are different: retaining an empty scheduled slot
may save switching while leaving latency unchanged. Compare both within the
same physical resources before attributing a throughput gain to sparsity.

## Numerical-model references added 2026-11-21

[MMA-Sim](../papers/2025-xie-mma-sim.md) and
[Accurate Models of NVIDIA Tensor Cores](../papers/2025-khattak-tensor-core-models.md)
provide references for instruction-level arithmetic modeling.
These two records cover abstract and bibliographic verification only; detailed
hardware coverage and numerical validation remain to read. They do not replace
a comparison against the particular instruction or device being modeled.

## Precision-dependent physical block dimensions

Supplement reviewed **2026-11-22**. [ShatterQuant](../papers/2026-walczak-shatterquant.md)
couples prepared weight precision to PE block dimensions. It is an existing
mapping comparator, with fixed 8-bit activations rather than an autonomous
activation-width selector.

## Prepared adaptive tiling versus live activation decisions

Supplement reviewed **2026-11-22**. [Adaptive Tiling](../papers/2018-kung-adaptive-tiling.md)
already adapts sparse filter coverage to fixed-size array calls. Its prepared
weight structure differs from live activation masks; neither fixed arrays nor
variable tile widths alone establish a new architecture/policy contribution.

## Accumulation topology is part of the architecture

Supplement reviewed **2026-11-23**. [MIAO](../papers/2026-wong-miao.md) assigns
different accumulation widths to physical stages in a weight-stationary array.
[FAST](../papers/2021-zhang-fast.md) supplies a variable-precision fMAC systolic
implementation; [Bucket Getter](../papers/2023-lo-bucket-getter.md) describes
integer accumulation buckets. These do not share an interchangeable PE
contract. Specify what is stationary, where partial sums live, how scales
align, and which additional states and wires a supported mode requires.

## Convolution mapping is part of the multiplier comparison

Supplement reviewed **2026-11-23**. [Zhou et al.](../papers/2021-zhou-implicit-convolution.md)
show an implicit channel-first mapping. The complete reduction includes the
input channels; short spatial taps alone do not determine input utilization.
Compare legal operand/partial-sum schedules before attributing idle lanes to
the multiplier geometry itself.

## Floating interfaces with integer intermediate state

Supplement reviewed **2026-11-23**. The technical description in
[US20250284460A1](../papers/2025-zhang-integer-fp-accumulation.md) already combines
integer intermediate accumulation, exponent tags, overflow handling and a gated
floating finalizer. A floating input/output interface does not reveal the
internal arithmetic. This source describes hardware mechanisms; it is not a
measurement of a released processor.

## Precision changes the reduction capacity, not necessarily output count

Supplement reviewed **2026-11-23**. [DynaCore](../papers/2026-guo-dynacore.md)
places additional low-precision work along K while retaining one accumulator
and output per PE. Its split-K partial sums are explicitly reduced before
leaving the array. This is an architectural comparator for fixed output width;
it does not imply that any alternative array can change its routing or retain
cross-call state for free.

## Convolution pipeline implementation comparator

[NVDLA v1 documentation](../papers/2026-nvidia-nvdla-winograd.md), reviewed
**2026-11-24**, separates atomic MAC work, shared operand buffering and accumulation.
Its release-dependent dimensions should not be inherited by another array.


## Photonic cores and sustainable operand delivery

Reviewed **2026-11-30**. [Lightening-Transformer](../papers/2024-zhu-lightening-transformer.md)
uses clock-domain buffers, optical operand broadcast and pre-ADC accumulation
to address costs surrounding its photonic core. The focused reading covers
architecture/dataflow and simulation assumptions, not reproduced hardware.

A faster core cannot accept independent fresh vectors faster than the feeder
supplies them. Distinguish propagation latency from initiation interval; charge
for weight programming, retained operands, conversions and result retirement.
Broadcast and accumulation change this balance only with compatible physical
resources. Integer-code precision and analog arithmetic/noise are separate
contracts; a photonic backend does not imply exact integer products.


## Hardware Winograd versus GPU software availability

Supplement reviewed **2026-11-30**. The [Arm Ethos-N78 specification](../papers/2020-arm-ethos-n78-winograd.md)
explicitly lists Winograd support in commercial NPU IP. Alongside NVDLA's
published RTL, this establishes real hardware design precedents, not a
universal speed ranking. A cuDNN restriction on a named GPU algorithm is not
evidence that Winograd is obsolete or inferior in specialized hardware.
Compare the same formats, area/resources, precision, buffers and workload
before selecting direct/implicit lowering or transform hardware.
## Decomposed arithmetic with fast convolution

[WRA-MF](../papers/2023-xiang-wra-mf.md), full-text refreshed 2026-12-02:
price additions, wider coefficients and transform hardware alongside DSP savings.



## Exploiting data encoding and reordering for low-power streaming in systolic arrays — 2026-12-02

[Canonical review](../papers/2023-peltekis-encoding-reordering.md). Runtime encoding/gating plus offline switching-aware weight reordering; publisher excerpts only. Separate the inspected mechanism, original evaluation scope and any proposed transfer to another datapath.


## Sparse Winograd Convolutional neural networks on small-scale systolic arrays — 2026-12-02

[Canonical review](../papers/2018-shi-sparse-small-systolic-winograd.md). Sparse Winograd, recursive memory layout and small-array co-design; fixed-model FPGA scope. Separate the inspected mechanism, original evaluation scope and any proposed transfer to another datapath.


## MaskPE: One Mask, Two Roles: Weight Placement and MAC Gating in Systolic Arrays — 2026-12-02

[Canonical review](../papers/2026-shih-maskpe.md). Position-preserving compressed weights and shared bitmap gating with RTL and bounded energy scope. Separate the inspected mechanism, original evaluation scope and any proposed transfer to another datapath.

## Paired-input runtime control

[Coffee](../papers/2026-chen-coffee-elastic-precision.md): calibrated online estimation and selection.

- [A Block Minifloat Representation for Training Deep Neural Networks](../papers/2021-fox-block-minifloat.md): see the canonical review and its comparison limits (reviewed2026-12-04).

[MINT](../papers/2026-usman-mint.md): see the canonical review for decision timing and arithmetic scope.

[ComPIM](../papers/2026-lee-compim.md): see the canonical review for compressed-domain placement and reader limits.

- [`seo2024versa`](../papers/2024-seo-versa.md): Intermediate output paths and buffered subarrays support sparse/dense execution, with condensed weights and software output restoration. Charge preparation, buffering and partial accumulation.

[hotfilter2023sparseblox](../papers/2023-hotfilter-sparse-blox.md): Prepared thresholds, live block pruning and sparse-address cache at the producer. Reading scope and limits are in the canonical review.

[urban2026approximatehaar](../papers/2026-urban-approximate-haar.md): Approximate-add/subtract Haar hardware; public abstract/intro scope, no transferred quality or energy numbers. Access and transfer limits are in the canonical review.

[inayat2021cpafactored](../papers/2021-inayat-cpa-gemmini.md): Factored carry/rounding logic trades PE arithmetic against doubled carry-save state and migration registers. Scope/assumptions are in the canonical review.

[wang2026mfsa](../papers/2026-wang-mfsa.md): Shared multi-format dot-product PEs and live block-scale rebasing; separate arithmetic support from autonomous statistics/policy. Scope/assumptions are in the canonical review.

[solimine2026precisionmemory](../papers/2026-solimine-precision-memory.md): Precision-dependent bandwidth, packing and SRAM skew layout can change the ranking of compute-array architectures. Scope/assumptions are in the canonical review.

[Application Aware Tuning of Reconfigurable Multi-Layer Perceptron Architectures](../papers/2018-sanaullah-mlp-tuning.md): Existing streaming maximum search, deferred requantization and coupled buffer/interface costs. Reading scope and transfer limits are in the canonical review (2026-12-05).

- Refreshed 2026-12-05: [Win-CIM: A Winograd-optimized full-Digital Computing-in-Memory accelerator for general convolution in CNNs](../papers/2026-xiao-win-cim.md). Abstract-only GWino/digital-CIM/RISC-V comparator; live activation policy and full-system cost remain unread.

- Refreshed 2026-12-05: [ConCeal: A Winograd convolution code template for optimising GCU in parallel](../papers/2025-chen-conceal.md). Primary abstracts: GCU Winograd partition/layout/parallel template; software speedups do not imply target-array costs.

- Refreshed 2026-12-05: [Residue number system in a photonic matrix accelerator](../papers/2023-hein-photonic-rns.md). Existing photonic/RNS/optional-Winograd disclosure; no reproduced cost or live residue-policy result.

- Refreshed 2026-12-05: [`lai2023arraywinograd`](../papers/2023-lai-array-winograd.md) gives an abstract-level hardware comparator for Winograd/kernel decomposition and configurable precision; exact multiplier and live-control details remain unread.

- Refreshed2026-12-05: [`cao2025hmsa`](../papers/2025-cao-hmsa.md): DSP/LUT systolic packing and hardware-guided precision plateaus are established; distinguish deployment search from live activation control.

- [PhotoFourier](../papers/2023-li-photofourier.md): established pre-ADC accumulation; model-specific conversion costs.

- [Optical Winograd disclosure](../papers/2023-mehrabian-optical-winograd-disclosure.md): inverse before ADC already described.

- [rojkov2026gainranging](../papers/2026-rojkov-gain-ranging-mac.md): Live exponent normalization and modeled conversion costs.


## Token-wise adaptive hardware comparator — 2026-12-06

See [LightNobel](../papers/2025-han-lightnobel.md) for preparation/runtime boundaries.

[Bit Fusion](../papers/2018-sharma-bit-fusion.md) is a strong configurable-width
and signedness comparator; count its shift-add and memory-interface costs.

[Sparse/outlier hardware disclosure](../papers/2024-shafiee-sparse-outlier-hardware-disclosure.md) already combines narrow LOW products and shared HIGH correction with residue buffers. Compare resident-PE repair against this existing architecture.

[QUQ](../papers/2024-geng-quadruplet-uniform-quantization.md) is a fixed-length
piecewise-format comparator with explicit decoder/product-shift support. Its
calibrated range parameters differ from an autonomous current-row controller.

[FlexiQ](../papers/2026-kim-flexiq.md) combines prepared channel/layout choices
with live workload-driven precision ratios and optional online bit extraction.
Separate those runtime mechanisms from autonomous current-row selection.


## Unequal operand widths and approximate merging — 2026-12-06

[Guo et al.](../papers/2021-guo-asymmetric-signed-multiplier.md) describe signed
unequal-width decomposition and reconfiguration. Their approximate merger is
an additional arithmetic change, so its FPGA result cannot substitute for an
exact native-odd-bit comparator or determine live activation-selection quality.


- [Integer-exact microscaling](../papers/2026-kang-integer-exact-microscaling.md): prepared-weight scale folding; distinguish live-activation control and simulated bypass.

Additional comparator: [Stochastic precision](../papers/2026-jin-stochastic-adaptive-quantizer.md).

Additional comparator: [zou2026mixfp4](../papers/2026-zou-mixfp4.md).

Additional comparator: [jang2025blockdialect](../papers/2025-jang-blockdialect.md).

Additional comparator: [chen2025oalama](../papers/2025-chen-oa-lama.md).

- [`rouhani2023microexponents`](../papers/2023-rouhani-shared-microexponents.md): Hardware-selected two-level exponents and modified dot reductions; calibration-free casting already exists.

- [FPGA QFlash](../papers/2026-lou-qflash-fpga.md): prepared quantization and live softmax state in fused HLS engines; distinct from the GPU QFlash current-scale implementation.

- [`urbinati2024sumtogether`](../papers/2024-urbinati-sum-together-design.md): Prepared precision and affine-correction hardware.

- [`hu2025signmagnitude`](../papers/2025-hu-sign-magnitude-dual-trees.md): SM/BLCS hardware; live selector unresolved.

- [Mannocci et al.](../papers/2026-mannocci-aimc-precision.md): Analog slice reconstruction and peripheral precision are coupled hardware costs.

- [BSDiT](../papers/2026-wang-bsdit.md): Diffusion-specific rotation/quantization hardware comparator; screened abstract only, exact runtime policy unresolved.

- [ATRQ](../papers/2025-cai-atrq.md): Embedded mixed-range records, split outlier PE and accumulator comparator; screened abstract, exact policy/format pending.

- [Kameleo](../papers/2026-geens-kameleo.md): Online workload-prefix precision selection; compare current-block adaptation, candidate-state costs and empirical quality guarantees.

- [Deltoris](../papers/2026-liu-deltoris.md): Temporal bit-sparse execution with cached-state and verification traffic; operator semantics and memory costs remain explicit.

- [BSViT accelerator](../papers/2024-wang-bsvit.md): Patch precision and dense/sparse bit-serial hardware; screened abstract, exact policy and code domains pending.

- [MCBP](../papers/2025-wang-mcbp.md): CAM pattern matching, shared intermediate sums and execution-aligned compressed storage are established hardware mechanisms; group and reconstruction costs remain explicit.

- [CoDR](../papers/2021-khadem-codr.md): combined weight reuse with stationary inputs/outputs; prepared encoding and metadata costs distinguish it from live activation-range control.

- Additional repetition comparator: [hegde2018ucnn](../papers/2018-hegde-ucnn.md) — Repeated-weight factorization, prepared indirection and paid dataflow/width costs; focused primary reading.

- Additional repetition comparator: [park2022rare](../papers/2022-park-rare-computing.md) — Live activation/weight repetition detection; institutional abstract and metadata, full mechanism unread.

- Additional repetition comparator: [medina2025sirena](../papers/2025-medina-sirena.md) — Nibble-level repetition and sparsity hardware; publisher abstract/snippets, full implementation unread.

- Complex-hardware comparator: [lee2023paq](../papers/2023-lee-polar-form-aware-quantization.md) — Polar-aware representation, accelerator support and complex-layer scheduling; institutional abstract only, detailed encoding/circuit unread.

- Further complex-hardware comparator: [lee2025cvmax](../papers/2025-lee-cvmax.md) — Polar shift quantization and dedicated acceleration; publisher abstract only, not a verified live Cartesian range controller.

- Complex-layout comparator: [vanzee2020onem](../papers/2020-vanzee-induced-complex-packing.md) — Implementing High-Performance Complex Matrix Multiplication via the 1M Method; see canonical review for accessed sections and comparison limits.

- Complex-layout comparator: [caday2026twom](../papers/2026-caday-modular-two-m.md) — The 2M Multiplication Algorithm for Complex Matrices; see canonical review for accessed sections and comparison limits.

- Complex-layout comparator: [yi2025halo](../papers/2025-yi-halo-complex-systolic.md) — HALO: Hybrid Systolic Arrays via Logical Partitioning for Acceleration of Complex-Valued Neural Networks; see canonical review for accessed sections and comparison limits.

Additional activity/approximation comparator: [Adaptive Energy—Accuracy Trade-Offs in Configurable MAC Architectures for AI Acceleration](../papers/2026-alnuayri-configurable-mac-energy.md) — Fixed-interface approximate MAC modes selected from energy availability; separate arithmetic safety and clock feasibility.

- Arithmetic-model comparators: [Fasi et al.](../papers/2021-fasi-tensor-core-numerics.md),
  [Valpey et al.](../papers/2025-valpey-smt-tensor-cores.md) and
  [GNFT](../papers/2025-khattak-gnft.md). Carry, alignment and normalization
  definitions must be matched before comparing inferred widths.
- [Ten-Four](../papers/2026-rout-ten-four.md): shared floating/integer fused datapath.

- [PaYN accelerator](../papers/2026-jin-payn-accelerator.md): Calibrated live dispatch, Sobol pairing and paid array/repacking organization.

- [Streaming Accuracy](../papers/2022-hsiao-streaming-accuracy.md): Balanced prefix generation and the separate requirement of stream independence.

- [Stochastic versus deterministic cost](../papers/2015-manohar-stochastic-deterministic-cost.md): Matched accuracy/reliability comparison includes representation and communication.

- [Low-cost SNG sharing](../papers/2020-salehi-low-cost-sng.md): Prepared LFSR permutations minimize average correlation; not full independence or a tail certificate.

- [MixDiT](../papers/2025-kim-mixdit.md): Prepared mixed-MX allocation, channel reorder and precision-flexible systolic execution; simulator-based hardware comparison.

- [Arithmetic Packing on Wide Integer Datapaths in DSP Primitives of Modern FPGA Devices](../papers/2026-borntraeger-arithmetic-packing.md): Signed DSP packing, paid spill tracking and convolution input generation; fixed array ports remain a separate constraint.

## Hardware randomized verification has established precedents

[Lisbôa–Erigson–Carro (2007)](../papers/2007-lisboa-matrix-checker.md),
`lisboa2007matrixchecker`, implements complementary binary Freivalds checks
in a combinational hardware example. Its single-result-error contract,
positive integer arithmetic and area/operation-count evaluation differ from
a relative dense approximation gate on a fixed tiled matrix array. Prepared
state, numerical allowances, data movement and early commitment still need
specific comparisons; the existence of hardware checking is not a new claim.

Additional comparator: [Arithmetic-information disclosure](../papers/2022-yang-multi-input-sticky-adder.md) — Distinguish available numerical metadata from a validated policy and complete hardware cost.

Additional comparator: [nathan2013rebits](../papers/2013-nathan-recycled-error-bits.md) — Architecturally recycled addition errors already support correction; compare complete state and dataflow costs.

- [`chowdhury2020tcumodel`](../papers/2020-chowdhury-tcu-model.md): Existing native-matrix abstract machine and conditional I/O reduction; pinned version does not model finite numerical precision.

- [`papadantonakis2009saturated`](../papers/2009-papadantonakis-saturated-accumulation.md): Existing compact saturated-accumulator transition and parallel composition; non-associativity alone is not a storage or sequential-work obstruction.

- [`hattangady2011bfpinterval`](../papers/2011-hattangady-bfp-interval-alu.md): Existing interval ALU, normalization instructions and synchronized scale/rounding; scalar service is not matrix-array throughput.

- [`hsu2023sam`](../papers/2023-hsu-sparse-abstract-machine.md): Focused primary reading of token streams, computed-zero cleanup and finite-memory modeling; compiler/code not audited.

- [`wu2026snipsnap`](../papers/2026-wu-snipsnap.md): Joint compression-format/dataflow search and an adaptive compression engine; primary abstract-only triage.

- [`feldman2024safmicroarchitecture`](../papers/2024-feldman-saf-microarchitecture.md): Pre-RTL microarchitectural overhead and SAF compilation are existing topics; repository abstract-only triage.

- [`ahmed2026shiftattention`](../papers/2026-ahmed-shift-accumulate-attention.md): Shift arithmetic, native instruction support and projected packed throughput are distinct.

- [`chen2010cpack`](../papers/2010-chen-cpack.md): Lossless dictionary hardware is a strong operand-storage comparator.
