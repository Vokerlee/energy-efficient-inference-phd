# 10 — Fast matrix multiplication for neural inference

[Liu](../papers/2026-liu-precision-complexity.md) studies formula choice under precision budgets. Distinguish quantizing a completed product from representing both operands exactly before multiplying.

[Quadratic complexity](../papers/2013-blaeser-quadratic-complexity.md) explains why divisions alone cannot bypass the continuous product bound. A shared record must serve all later choices.

[Restricted biclique covers](../papers/2018-epasto-restricted-biclique.md): Verify which resource is restricted before importing complexity results.

[Generalized covering designs](../papers/2011-bailey-generalized-covering.md): Cover availability and executable zero-padded partial products have separate obligations.

[Multilinear block terms](../papers/2024-domanov-multilinear-block-terms.md): A sum of bounded-mode bilinear primitives already has a tensor-decomposition model.

[Tucker and mode ranks](../papers/2009-kolda-tensor-decompositions.md): Existing algebraic foundations; physical adapters and finite arithmetic remain paid.

Additional comparator: [Conservative AMM v5](../papers/2026-uhlmann-conservative-amm-v5.md) — Protected exact components are paid; the earlier exact dense theorem was withdrawn.

Additional comparator: [Output-sketch AMM](../papers/2026-uffenheimer-output-sketch-amm.md) — Expected output-relative error differs from a cheap observer or native-tile speedup.

Additional comparator: [ren2026converttwice](../papers/2026-ren-persistent-ozaki-chains.md) — Persistent residue chains with prepared drop planning; base extension restores range, not lost precision.

Additional comparator: [arora2025tensorright](../papers/2025-arora-tensorright.md) — Symbolic tensor rewrite verification with explicit reduction and finite-precision boundaries.

Synthesis comparator: [lacelle2026fmmcatalogue](../papers/2026-lacelle-fmm-catalogue.md) — Verified scheme/derivation/citation layers and scoped dominance pruning; compare source-dependent legality separately from monotone shape costs.

Synthesis comparator: [holtz2025alternativebases](../papers/2025-holtz-alternative-bases.md) — Prepared sparse alternative bases and recursion-order optimization; live source-range and finite-array constraints need separate comparison.

Additional comparator: [HAWC](../papers/2022-xie-hawc.md) — Prepared floating kernels and cache/register blocking are established controls.

Additional comparator: [QuaRot](../papers/2024-ashkboos-quarot.md) — Check the transform axis, affine parameters and physical cost of the unfused operations.

Additional comparator: [Precompression Quality-Control Algorithm for JPEG 2000](../papers/2006-chang-precompression-quality.md) — Predicting truncation before entropy coding separates saved downstream work from estimator error and buffering.

Additional comparator: [Efficient Rate Control for JPEG-2000](../papers/2006-yu-jpeg2000-rate-control.md) — Greedy marginal allocation and integrated coding expose search, discarded-work and buffering costs.

Reviewed: **2026-11-08**. Five new focused primary sources.
This is a distinct research pilot, not an extension to implement alongside
every quantization and sparsity experiment.

## What is established

Fast multiplication can reduce multiplication counts while adding linear
combinations and a different execution schedule.
[Strassen Reloaded](../papers/2016-huang-strassen-reloaded.md) shows why
implementation details influence practical crossover.
[AlphaTensor](../papers/2022-fawzi-alphatensor.md) adds hardware-oriented
algorithm discovery. Neither makes multiplication count an energy estimate.

The arithmetic domain is essential: a valid identity over a finite field is
not automatically a valid identity over the reals. Verify each candidate's
coefficients and domain before treating it as neural matrix multiplication.
[Winograd's analysis of polynomial products](../papers/1977-winograd-field-constants.md)
gives a case in which the choice of constants changes the minimum product
count. His [monograph](../papers/1980-winograd-arithmetic-complexity.md)
covers the polynomial and FIR-filter constructions used to define these
arithmetic baselines.

## Fixed-size systolic interpretation

A single Strassen level replaces eight ordinary block multiplications with
seven, plus additions/subtractions and result recombination. The blocks must
ultimately be decomposed into supported physical operations.

Potential savings compete with:

- constructing temporary operands and partial outputs;
- padding and shape mismatch;
- extra storage and movement;
- changes to arithmetic precision and overflow headroom;
- lost reuse or pipeline overlap.

This is a derived accounting framework, not a predicted speedup.
The right comparison uses identical array resources, memory budget, supported
formats, and a conventional dense mapping optimized to the same standard.

## Interaction with quantization

Pre-additions change value ranges. Quantizing operands before forming linear
combinations and quantizing the combinations themselves are different algorithms.

Independent scales cannot be ignored during additions. Wider temporary
arithmetic or additional rescaling can erase part of the multiplier saving.
Repeated levels can amplify range and cancellation issues.

[Fast linear algebra stability](../papers/2007-demmel-fast-linear-algebra.md)
shows that broad stability claims need explicit assumptions. It does not
establish that a particular BF16/FP8 implementation preserves model quality.

## Convolution alternatives belong in the comparison

[Winograd filtering](../papers/2016-lavin-fast-convolution.md) reduces
multiplication work for suitable small convolutions, while
[error analysis](../papers/2019-barabasz-winograd-error.md) exposes numerical
trade-offs. Compare its transforms against the actual im2col/direct mapping,
not just the original logical MAC count.

A transform-based convolution and a new matrix multiplication algorithm are
different mechanisms. Report their benefits separately before considering
composition.

## A bounded first pilot

Start with one verified real-arithmetic scheme and one recursion level:

1. implement an exact/high-precision reference decomposition;
2. map every suboperation to fixed physical tiles;
3. count additions, temporary traffic, and issued matrix operations;
4. introduce controlled numerical formats;
5. run the modified computation in complete networks.

Sweep rectangular shapes and small/large reductions around alignment
boundaries. Include adversarial cancellation and realistic activations.
Keep useful-operation accounting separate from physical execution.

Potential algorithm selection by runtime shape is a later step. Avoid online
search or many schemes before a single candidate shows a quality–energy
benefit over a strong baseline.

## Search record and limits

Web searches on **2026-11-08** covered Strassen Reloaded, AlphaTensor,
fast-linear-algebra stability, Winograd convolution, and its numerical analysis.
Full-text focus: arithmetic domains, finite-size overhead, and precision.

A [2026 fast-multiplication catalog](https://arxiv.org/abs/2606.13408) was
screened as a future search lead; its individual schemes were not verified here.
The current selection is foundational rather than an exhaustive catalog of
2025–2026 algorithms.

No scheme has been implemented in our engine and no new neural-network
energy/quality result or novelty claim is established.

## Recent specific comparators

Supplement screened **2026-11-22** at primary-abstract level; detailed reviews
remain pending and no results were reproduced.

- [SubCuber](../papers/2026-jangda-subcuber.md) generates fused shape/GPU-dependent CUDA schedules.
- [Strassen with dynamic block quantization](../papers/2025-chiu-strassen-dynamic-quantization.md) is explicitly described for ViT in an official 2025 conference poster abstract.
- [FP8 coefficient optimization](../papers/2026-xie-fp8-fast-matmul.md) studies numerical differences between exact multiplication realizations under a specified model.

These sources constrain broad novelty claims without establishing that every
runtime selection, finite-memory mapping or error-control problem is covered.
Do not label Strassen-plus-quantization or GPU schedule generation as new solely
because the foundational review did not contain these recent comparators.

## Quantized Winograd in diffusion already has direct precedents

Focused supplement **2026-11-24**. [Pan et al.](../papers/2025-pan-group-quantized-winograd.md)
combine dynamic group activation scales, synthetic-data optimization of transform
scales and diffusion inference. [PAW](../papers/2023-chen-paw-winograd.md), reviewed
at abstract level, already addresses full quantization and factorized scales.
Generic Winograd-plus-dynamic-quantization is therefore not a new contribution.
Compare offline transform preparation with any current-tile rule, including
input/output transforms, extra transformed-weight capacity, fixed matrix tiles
and the FP32 result path. Fewer products can coexist with more intermediate
traffic. Do not transfer CPU latency into systolic energy.

## Hardware baselines for transform and reduction ordering

Reviewed **2026-11-24**. [Tap-wise quantization](../papers/2022-andri-tap-wise-winograd.md)
requires matched transform/compute rates. [Hattink et al.](../papers/2020-hattink-winograd-memories.md)
already accumulate spatial partial outputs and discuss summation before inverse
transforms. Neither generic fusion nor this reordering alone is new.

## Transform and geometry comparators

Supplement reviewed **2026-11-24**. [Channel balancing](../papers/2022-chikin-winograd-balancing.md),
[quantization-friendly transforms](../papers/2024-protsenko-quantization-friendly-winograd.md)
and [Wino Vidi Vici](../papers/2024-mori-wino-vidi-vici.md) distinguish calibration,
model-independent preparation and training. [Concentration–alignment analysis](../papers/2026-federici-concentration-alignment.md)
provides a direct geometry comparator at abstract-reading scope. These broad
connections are established; a new live mechanism needs a specific difference
and matched numerical/cost evidence. Individual records state reading limits.

## Prepared tile selection and specialized transform costs

[Ji et al.](../papers/2021-ji-winograd-tile-fusion.md) already select Winograd
tiles from layer-dependent total-work models. [Hybrid CIM](../papers/2025-guo-winograd-hybrid-cim.md)
already accelerates output transforms. Reviews dated **2026-11-24** retain
publication/reading limits; broad titles do not resolve every live-controller case.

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

## Transform headroom under another cost model

Reviewed **2026-12-01**. [UFO](../papers/2026-zeng-ufo.md), Sections IV-A/V,
explicitly bounds extra transform bits and jointly selects quantized Winograd
with trained precision/outlier handling. Its secure-inference bit-serial
protocol differs from fixed integer arrays. Transfer the need to charge bit
extensions; do not transfer communication gains into SRAM/energy claims.
## Precision growth and approximate hardware arithmetic

[Yan et al.2025](../papers/2025-yan-winograd-hardware.md) is another
quantized Winograd hardware comparator. Only its abstract was accessible;
runtime activation policies and whole-chip energy remain unverified.

## General fixed-point inner-product reformulation

[FFIP](../papers/2024-pogue-ffip.md) already changes systolic processing
elements to exploit fast inner products beyond convolution. Include width,
state and controller costs; multiplier reduction alone is not energy evidence.


## Polynomial convolution and overlapping output geometry

[Wang et al.](../papers/2025-wang-karatsuba-convolution.md), reviewed
2026-12-01, already implement integer Karatsuba convolution in FPGA hardware.
Their overlapping partial-output construction differs from valid filtering
on independent output tiles. Compare the same completed output region,
intermediate widths and output-accumulation traffic; neither scalar product
counts nor FPGA LUT savings determine matrix-array energy.

## Existing Winograd–Strassen combination

[Zhao et al.](../papers/2018-zhao-strassen-winograd.md), reviewed2026-12-01,
already combine Winograd and Strassen with transform reuse. A runtime
integer proposal needs a more specific contribution than combining known
fast identities. Match legal intermediate precision, fixed physical K/N,
source scans, prepared weight traffic and output updates; the paper's CPU
layer timings are not chip timing or whole-network quality evidence.

## Intermediate width can change the preferred identity

[Meng and Brothers](../papers/2019-meng-integer-winograd.md), reviewed
2026-12-01, already trade extra real products for smaller integer filter
width using complex interpolation and conjugate reuse. Compare legal
physical operands and reconstruction traffic, rather than choosing an
identity solely by scalar multiplication count.

## One-axis fusion and workload grouping already exist

[WinRS](../papers/2025-zhang-winrs.md), screened2026-12-01 at primary indexed
excerpt scope, uses one-dimensional decomposition and fused Tensor-Core
kernels for filter gradients. Choosing one-axis filtering or small workspace
alone is not a new inference contribution. Check current-range decisions,
fixed integer interfaces and actual source/weight/output paths separately.


## Exact residue-domain integer filtering

[Liu and Mattina 2020](../papers/2020-liu-residue-winograd.md) is a strong baseline for large-tile integer Winograd without transform clipping. Multiple residue products and a sufficient signed reconstruction range are required; include modular conversion, additional weight planes, buffering and reconstruction rather than counting only the smaller transform grid.

Reviewed **2026-12-01**. [Asymmetric quantization of multiple-and-accumulate operations in deep learning processing](../papers/2019-lin-asymmetric-mac.md): Hardware asymmetric MAC and explicit Winograd offset correction precede a new range selector. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-01**. [Method and apparatus for efficient winograd convolution](../papers/2021-lg-efficient-winograd.md): Winograd affine parameters and QAT without bit expansion are existing disclosure. Reading scope and limits are stated in the canonical review.

## Interpolation points and actual deployment cost

[NOVA](../papers/2025-lohia-nova.md), reviewed 2026-12-02, provides a
model-independent point-search comparator. Verify convolution identities,
constant-transform arithmetic, intermediate widths and prepared-weight
storage; unchanged elementwise multiplication counts do not imply free
hardware substitution.

## Symbolic Fourier convolution and error identities

[SFC](../papers/2024-he-symbolic-fourier-convolution.md), reviewed 2026-12-02. An existing real-product alternative to Winograd. The canonical review records an independently checked inconsistency in the printed error identity; keep algebra and invertibility assumptions explicit.

## Symbolic transform implementation baseline

[Mazaheri et al.](../papers/2020-mazaheri-symbolic-winograd.md) establish symbolic recipes and CSE; charge storage and changed rounding explicitly.

- [`gui2026airwino`](../papers/2026-gui-airwino.md): Indexed primary excerpts describe 2D/3D ARMv8 Winograd; full method and target-hardware transfer remain unreviewed.

- [`lan2017winograd3dgpu`](../papers/2017-lan-winograd-3d-gpu.md): Established tensor-product3D transforms, separate-coordinate matrix products and inverse-transform overhead; GPU timing is not target-array cost.

- [`qin2025lowrankwinograd`](../papers/2025-qin-low-rank-winograd-3d.md): Final2025letter plus supplement combine trained low-rank3D Winograd updates, coordinate-column sparsity and compact ARM inference. Do not equate arithmetic-reduction ratios with hardware cycles.

[krishna2026zerodspwavelet](../papers/2026-krishna-zero-dsp-wavelet.md): Multiplier-free LL frontend; same-flow AvgPool and arithmetic replay expose transfer limits. Reading scope and limits are in the canonical review.

[Input-dependent IDWT1998](../papers/1998-fernandez-input-dependent-idwt.md): inverse zero skipping is established; bitmap, buffering and output service remain costs.

[shi2026hatq](../papers/2026-shi-hatq.md): Folded transform normalization; distinguish live PTQ ranges, prepared strategies and deployment overhead.

[marchand2001haarhardware](../papers/2001-marchand-haar-hardware.md): Pipelined Haar cells and cheap dyadic normalization are established technical mechanisms.

[buratti2026trewa](../papers/2026-buratti-trewa.md): Live attention-entropy-guided wavelet token reduction; distinguish batch-dependent policy from local matrix-input coding. Access and transfer limits are in the canonical review.

[urban2026approximatehaar](../papers/2026-urban-approximate-haar.md): Approximate-add/subtract Haar hardware; public abstract/intro scope, no transferred quality or energy numbers. Access and transfer limits are in the canonical review.

- Refreshed 2026-12-05: [WiFlow: A Precision-Scalable DNN Training Accelerator Through Winograd Algorithm and Dataflow Co-Design](../papers/2026-wang-wiflow.md). Abstract-only training comparator for precision-scalable Winograd, channel augmentation and hierarchical reuse; detailed live policy unread.

- Refreshed 2026-12-05: [Win-CIM: A Winograd-optimized full-Digital Computing-in-Memory accelerator for general convolution in CNNs](../papers/2026-xiao-win-cim.md). Abstract-only GWino/digital-CIM/RISC-V comparator; live activation policy and full-system cost remain unread.

- Refreshed 2026-12-05: [A high-energy-efficiency object detection accelerator based on the winograd algorithm and deep configurable row cache](../papers/2026-xue-winograd-row-cache.md). Publisher snippets: configurable Winograd row buffers and layer-dependent reuse with INT8; exact runtime range/precision policy unread.

- Refreshed 2026-12-05: [A Winograd-Convolution-Based Accelerator on FPGA for Real-time Object Detection with Effective On-chip Buffer Access Patterns](../papers/2025-lee-winograd-buffer.md). Institutional abstract: stride-two Winograd/tile access and PTQ; compare inter-layer layout costs, not just multiplication counts.

- Refreshed 2026-12-05: [ConCeal: A Winograd convolution code template for optimising GCU in parallel](../papers/2025-chen-conceal.md). Primary abstracts: GCU Winograd partition/layout/parallel template; software speedups do not imply target-array costs.

- Refreshed 2026-12-05: [Residue number system in a photonic matrix accelerator](../papers/2023-hein-photonic-rns.md). Existing photonic/RNS/optional-Winograd disclosure; no reproduced cost or live residue-policy result.

[Bell–Garland sparse vector kernels](../papers/2008-bell-garland-spmv.md): ELL/HYB padding and gather costs are established; transfer limits are explicit (2026-12-05).

- [DropSW](../papers/2026-andersen-dropsw.md): traffic-aware fast-GEMM crossover; distinct from convolution Winograd.

- Refreshed 2026-12-08: [Beyond linear polynomials](../papers/2019-barabasz-nonlinear-polynomial-winograd.md) broadens the Winograd transform/accuracy comparator; simulated BF16 recognition and product counts do not establish fixed-array traffic or energy.

- Additional repetition comparator: [hegde2018ucnn](../papers/2018-hegde-ucnn.md) — Repeated-weight factorization, prepared indirection and paid dataflow/width costs; focused primary reading.

- Additional repetition comparator: [park2022rare](../papers/2022-park-rare-computing.md) — Live activation/weight repetition detection; institutional abstract and metadata, full mechanism unread.

- Additional repetition comparator: [medina2025sirena](../papers/2025-medina-sirena.md) — Nibble-level repetition and sparsity hardware; publisher abstract/snippets, full implementation unread.

- Complex-quantization comparator: [geng2026complexfield](../papers/2026-geng-complex-field-quantization.md) — Trained real/imaginary coupling and layer widths; indexed training/method sections, not autonomous current-group range selection.

- Complex-hardware comparator: [lee2023paq](../papers/2023-lee-polar-form-aware-quantization.md) — Polar-aware representation, accelerator support and complex-layer scheduling; institutional abstract only, detailed encoding/circuit unread.

- Further complex-hardware comparator: [lee2025cvmax](../papers/2025-lee-cvmax.md) — Polar shift quantization and dedicated acceleration; publisher abstract only, not a verified live Cartesian range controller.

- Exact-fast-product comparator: [xie2026prefixfmm](../papers/2026-xie-prefix-invariant-fmm.md) — Bounded integer intermediates, calls confined to scale groups and prescribed rescaling order certify a reference operator; algebraic rank and fixed-array issue count remain distinct.

- Complex-layout comparator: [vanzee2020onem](../papers/2020-vanzee-induced-complex-packing.md) — Implementing High-Performance Complex Matrix Multiplication via the 1M Method; see canonical review for accessed sections and comparison limits.

- Complex-layout comparator: [caday2026twom](../papers/2026-caday-modular-two-m.md) — The 2M Multiplication Algorithm for Complex Matrices; see canonical review for accessed sections and comparison limits.

- Complex-layout comparator: [yi2025halo](../papers/2025-yi-halo-complex-systolic.md) — HALO: Hybrid Systolic Arrays via Logical Partitioning for Acceleration of Complex-Valued Neural Networks; see canonical review for accessed sections and comparison limits.

- [WO2020135093A1](../papers/2020-yi-winograd-overflow-transform-scaling.md): primary Figure 2 checks current transformed-input overflow and jointly rescales input/weight transforms; finite exactness and prepared-weight costs remain distinct.

- [High-Rate Quantized Matrix Multiplication I](../papers/2026-ordentlich-high-rate-matmul.md): Generic quantized-MatMul rate/distortion; expected asymptotic bounds differ from live certificates.

## Balancing arithmetic and algorithmic approximation

[Carson (2026)](../papers/2026-carson-balancing-inexactness.md),
`carson2026balancinginexactness`, reviews precision choices coupled to sparse
and low-rank approximation. This is a comparator for joint methods, rather
than a live neural inference algorithm or evidence of target-array benefit.

Additional comparator: [rump2012fastinterval](../papers/2012-rump-fast-interval-matmul.md) — Verified interval matrix multiplication already trades enclosure width against matrix products and discusses inexpensive max-based error estimates; native-code joins need explicit arithmetic and observation contracts.

- [`ballard2011minimizing`](../papers/2011-ballard-minimizing-communication.md): Classical projection/segment bounds; distinguish resident tile capacity from complete communication.

- [`chowdhury2020tcumodel`](../papers/2020-chowdhury-tcu-model.md): Existing native-matrix abstract machine and conditional I/O reduction; pinned version does not model finite numerical precision.
- [`dumas2011kronecker`](../papers/2011-dumas-kronecker-packing.md): Existing compressed matrix arithmetic and separate compression/multiplication/extraction costs; numeric output packing is not automatically a new neural algorithm or a narrow native operand format.

- [`ballard2016stability`](../papers/2016-ballard-fast-matmul-stability.md): Coefficient growth, accumulation depth and input properties are established stability dimensions.

- [`taoLectureSumsets`](../papers/undated-tao-sumset-lectures.md): Classical sumset growth constrains exact finite-alphabet mixing, distinct from real tensor rank.

- [`burgisser2003bounded`](../papers/2003-burgisser-bounded-coefficients.md): Existing bounded-coefficient circuits price algebraic preparation but do not enforce finite-word closure.

- [`anastasia2012computationchannel`](../papers/2012-anastasia-computation-channel.md): Adaptive statistics, quantization and floating arithmetic packing already have a throughput/distortion apparatus.

- [`won2022ulppack`](../papers/2022-won-ulppack.md): Integer guard fields, wider results and amortized extraction are mandatory arithmetic-packing controls.

- [`kawase2016composition`](../papers/2016-kawase-composition-ordering.md): Affine composition ordering is an existing comparator for mixed-radix magnitude minimization; cached layouts and finite native formats add separate constraints.
