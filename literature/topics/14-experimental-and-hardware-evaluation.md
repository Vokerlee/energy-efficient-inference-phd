# 14 — Portable experiments and credible hardware evaluation

[Biased rounding](../papers/2020-xia-improved-stochastic-rounding.md) and [diffusion de-biasing](../papers/2025-anonymous-debiasing-diffusion.md): Distinguish a changed numerical objective, claimed model quality, inspected methods and independently verified implementation.

[Lancaster copulas](../papers/2026-koudou-lancaster-copulas.md): Matching margins and selected moments does not replace checking the dependence needed by a specified numerical observable.

[One-sided QMC bounds](../papers/2024-gnewuch-nonnegative-discrepancy.md): A violated ideal premise matters through its effect on the specified observable and admissible slack.

[Hammersley nets](../papers/2006-kritzer-hammersley-nets.md): Binary-rank guarantees do not establish device-law correspondence.

[Quack packed rounding](../papers/2026-quack-packed-stochastic-rounding.md): Source-reported device correspondence is distinct from an independently checked native execution.

[PTX stochastic conversion](../papers/2025-nvidia-ptx-stochastic-conversion.md): Distinguish documented random-bit allocation from a verified joint device law.

[Strong multiply-add-shift](../papers/2015-thorup-high-speed-hashing.md): Word-processor hashing cost does not establish accelerator RNG cost.

[Orthogonal arrays](../papers/2002-rains-orthogonal-arrays.md): Seed-state optimality alone establishes no native cost advantage.

[Pairwise dither](../papers/2026-lin-pairwise-dither.md): Representation length excludes shared randomness; price its implementation separately.

[Fidelity regret](../papers/2026-flynn-fidelity-regret.md): Distinguish model approximation from changing the objective being ranked.

[Operational validation](../papers/2016-sargent-operational-validation.md): Define the question, applicability domain and acceptable discrepancy before validating a simulator; implementation verification answers a separate question.

[Cardinality-constrained multicuts](../papers/2009-bentz-cardinality-multicut.md): A shared cardinality keyword is insufficient; verify what is counted and how the numerical source maps to that graph problem.

[Bipartite maximum matching](../papers/1973-hopcroft-karp-matching.md): Treat structural certificate preparation separately from source-statistic acquisition and modeled device work.

[Local histogram algebra](../papers/2022-sporring-local-histogram-algebra.md): Test numerical cost claims against one consistent underlying source, rather than a Cartesian product of overlapping marginal statistics.

[Hysteresis operators](../papers/2022-brokate-hysteresis-operators.md): Classical relay memory explains why equality of terminal smoothed statistics is weaker than preservation of adaptive execution; retain rounding, event clocks and cost observations.

[High-rate MatMul II](../papers/2026-ordentlich-high-rate-matmul-ii.md): Expected distortion and compressed-weight bandwidth concern a specified dequantize-then-compute setting; retain encoder/decoder information and execution assumptions.

[Dual-Delta Testing](../papers/2026-xie-dual-delta-testing.md): Separate paired numerical diagnostics from proved equivalence and preservation of adaptive policy comparisons.

[Zonotopic quantization analysis](../papers/2026-debbas-zonotopic-quantization.md): Distinguish an optimal convex relaxation from preservation of a resource decision.

[Robust scenario reduction](../papers/2023-goerigk-scenario-reduction.md): Recourse can distinguish an original scenario set from its convex hull.

[Adjustable robust optimization](../papers/2004-ben-tal-adjustable-robust.md): Independent source coordinates do not imply independent overlapping packet constraints.

[FPChecker rounding-error documentation](../papers/2026-llnl-fpchecker-rounding-docs.md)
describes paid FP64 recomputation for instrumented FP32 operations.

[PACE](../papers/2026-pace-cascaded-approximation.md) supplies strong static
and time-sharing comparisons; model-based energy and confidence-order
assumptions need separate validation.

[Pine](../papers/2021-izycheva-pine-invariants.md) is a methodological comparator
for discovering and checking finite-arithmetic invariants; simulations alone
do not establish its accepted invariant.

[PACS publisher abstract](../papers/2026-gu-precision-miscalibration.md)
motivates checking the observer as well as the approximate computation;
unread algorithm formulas and reported overheads are not verified premises.

[Learn then Test](../papers/2021-angelopoulos-learn-then-test.md) distinguishes
simultaneous candidate validation, subsequent selection and data-independent
test ordering; actual candidate rollout and reference costs remain paid.

[Conformal Adaptation](../papers/2026-zaman-conformal-adaptation.md) separates
calibration of a coarse selection loss from empirical final-output metrics;
its local-refinement and exchangeability assumptions remain explicit.

[Janson](../papers/2004-janson-partly-dependent-sums.md) is a classical
dependency-aware concentration comparator; retain actual random-error
ownership when pooling reused outputs.

Additional comparator: [Output-sketch AMM](../papers/2026-uffenheimer-output-sketch-amm.md) — Separate global error, coordinate noise, sampled scalar work and physically issued blocks.

Additional comparator: [Conditioned angle bounds](../papers/2012-lin-sinnamon-wielandt.md) — Estimated spectra, certified enclosures and actual operator scope are separate evidence.

Additional comparator: [Cross-time directional selection](../papers/2026-naouali-cross-time-directions.md) — Paired direction replay and numerical floors require explicit experimental controls.

Additional mathematical comparator: [Imai–Iri approximation](../papers/1986-imai-iri-polygonal-approximation.md) — Minimum size is relative to the permitted approximation class; distinguish graph construction, selection and hardware evaluation costs.

Additional mathematical comparator: [Concave tangent approximation](../papers/2012-magnanti-concave-piecewise-approximation.md) — A table-approximation guarantee compares declared functions, not missing-observation uncertainty or neural quality.

Additional comparator: [Simba / AUQ](../papers/2025-ben-basat-simba.md) — Codebook metadata, reconstruction and RNG must be priced at the deployed reuse granularity; manuscript and publisher reading scopes are distinct.

Additional comparator: [ECASQ](../papers/2026-ben-basat-entropy-constrained-asq.md) — Ideal entropy-plus-metadata accounting excludes framing/redundancy; time-sharing differs from a hard single-action hardware budget.

Additional comparator: [QUIVER](../papers/2024-ben-basat-quiver.md) — Compare actual weighted C++ variants and level-count guarantees; include range preparation, decoding and the distinction between source MSE and network quality.

Additional comparator: [Reproducible ExGEMM](../papers/2016-iakymchuk-reproducible-gemm.md) — A correctly rounded real product is a distinct reference; preserve the reported baseline and charge filtering/storage.

Additional comparator: [Integer GEMM error analysis](../papers/2026-abdelfattah-integer-gemm-analysis.md) — Accurate real-product reconstruction differs from reproducing a device's ordered rounding; compare both arithmetic and paid work.

Additional comparator: [Low-rank certification information](../papers/2026-liu-low-rank-certification-information.md) — Certifying accuracy has a cost distinct from constructing a sufficiently accurate approximation.

Additional comparator: [Quadratic-form sketches](../papers/2015-andoni-sketching-quadratic-forms.md) — State whether a guarantee covers one fixed query, all queries or a feedback-dependent query sequence.

Additional comparator: [Active anytime risk control](../papers/2024-xu-active-anytime-risk.md) — Query probabilities and target-population assumptions must accompany selective expensive-reference measurements.

Additional comparator: [ApproxQA](../papers/2017-wang-approxqa.md) — Checker error distributions, transitions and recovery costs belong in the evaluated quality/energy contract.

Additional comparator: [Randomized trace confidence](../papers/2011-avron-randomized-trace.md) — Unbiased probe averages and validated upper certificates are different evidence.

Additional comparator: [Complementary Lattice Correction](../papers/2026-nguyen-complementary-lattice-correction.md) — Preserve the theorem's correction/support/statistics assumptions when comparing safe correction mechanisms.

Additional comparator: [Sum-product error graphs](../papers/2025-castro-sum-product-rounding.md) — Preserve actual reuse and randomness dependencies when constructing a numerical certificate or simulator comparison.

Additional comparator: [Probabilistic neural rounding analysis](../papers/2026-beuzeville-neural-rounding.md) — Distinguish a stipulated numerical-noise law, empirical cancellation and an implemented finite-arithmetic certificate.

Additional comparator: [Optimal moment inequalities](../papers/2005-bertsimas-optimal-moment-inequalities.md) — A tight bound is relative to declared support and moments; sharpness and hardware implementation cost require different evidence.

Additional comparator: [PTX sparse MMA contract](../papers/2026-nvidia-sparse-mma-contract.md) — Validate every fragment and metadata encoding on exact small-integer controls before numerical characterization.

Additional comparator: [Dissecting Tensor Cores](../papers/2022-sun-dissecting-tensor-cores.md) — Inspect sparse/dense instruction shape and numerical scope separately from timing similarity.

Additional comparator: [Maximal couplings](../papers/2020-jacob-maximal-couplings.md) — Compare whole-vector probability with scalar matches and charge rejection tails, density work and finite support.

Additional comparator: [FIFO precision control](../papers/2026-papadopoulou-fifo-precision.md) — Check displayed aggregates and evaluation scope.

Additional comparator: [zhang2023qebverif](../papers/2023-zhang-qebverif.md) — Fully quantized differential reachability plus MILP; quantizer modeling differs from arbitrary device arithmetic.

Additional comparator: [paulsen2020neurodiff](../papers/2020-paulsen-neurodiff.md) — Paired ReLU convex bounds and selective symbolic state; finite hardware semantics need separate justification.

Additional comparator: [paulsen2020reludiff](../papers/2020-paulsen-reludiff.md) — Direct difference propagation with outward rounding; compare the actual reference and observation contract.

Additional comparator: [arora2025tensorright](../papers/2025-arora-tensorright.md) — Symbolic tensor rewrite verification with explicit reduction and finite-precision boundaries.

Additional comparator: [ling2005dynamicbits](../papers/2005-ling-dynamic-bit-assignment.md) — Classical propagated-uncertainty bit allocation under a fixed rate; assumptions bound optimality.

Synthesis comparator: [lacelle2026fmmcatalogue](../papers/2026-lacelle-fmm-catalogue.md) — Verified scheme/derivation/citation layers and scoped dominance pruning; compare source-dependent legality separately from monotone shape costs.

Synthesis comparator: [holtz2025alternativebases](../papers/2025-holtz-alternative-bases.md) — Prepared sparse alternative bases and recursion-order optimization; live source-range and finite-array constraints need separate comparison.

Additional comparator: [pollock2016exactstrong](../papers/2016-pollock-exact-strong-diffusion.md) — Retrospective random decisions from refining bounds; finite expected work needs more than convergence.

Additional comparator: [debortoli2025speculativediffusion](../papers/2025-de-bortoli-speculative-diffusion.md) — Exact-law Gaussian reflection with batched target verification; latency accounting differs from compute-bound energy.

Additional comparator: [andena2026mixedrk](../papers/2026-andena-mixed-precision-runge-kutta-review.md) — Abstract-level survey of precision, roundoff and integration order.

Additional comparator: [alsayed2026adaptiverk](../papers/2026-al-sayed-adaptive-runge-kutta.md) — Embedded adaptive RK with prescribed mixed-precision stage patterns.

Additional comparator: [kadric2016accurate](../papers/2016-kadric-accurate-parallel-accumulation.md) — Correctly rounded exact sum; ordered intermediate rounding is a distinct target.

Additional comparator: [zhang2025fpannetworks](../papers/2025-zhang-accumulation-network-verification.md) — Arithmetic-network verification through a conservative integer abstraction.

Additional comparator: [xie2026mmasimv3](../papers/2026-xie-mma-sim-v3.md) — GPU-accelerated exact simulation exists; instruction arithmetic contracts differ.

The December 11 pinned artifact refresh also finds TPU models and explicit
intermediate truncation. Paper-era future-work statements do not establish
current implementation gaps, and FP32 output storage does not identify carry
precision or the placement of an external accumulator merge.

Additional comparator: [khodaiemehr2026zivsumcheck](../papers/2026-khodaiemehr-ziv-sumcheck.md) — Once-rounded reference; generic guards leave native-order certification open.

Additional comparator: [kapre2007optimistic](../papers/2007-kapre-optimistic-fp-accumulation.md) — Exact ordered sum via speculative prefixes and iterative correction.

Additional comparator: [bhatia2000variance](../papers/2000-bhatia-davis-variance.md) — Known range/mean variance bound; distinguish retained moments, population weights and conservative finite arithmetic.

Additional comparator: [machgen2026openvc](../papers/2026-machgen-open-vc-attention.md) — Pinned ExpCast implementation, traversal and paid value repair; private captures and source-specific Q/K sensitivity diagnostics.

Additional comparator: [wei2026witprobe](../papers/2026-wei-witprobe-attention-memory.md) — Typed update/select/read contracts and explicit metric bridges; distinguish available witnesses, certification strength and deployed evidence.

Additional comparator: [chan1983variance](../papers/1983-chan-sample-variance.md) — Established pairwise/shifted variance algorithms; unweighted source results need a separate weighted finite contract.

Additional comparator: [higham2002accuracy](../papers/2002-higham-numerical-accuracy.md) — Rounding-model and arithmetic-contract foundation; reading covers publisher excerpts and the author lecture, not the full book.

Additional comparator: [tariq2016weightednoise](../papers/2016-tariq-weighted-noise-shaping.md) — Prepared receiver-weighted filter design; deterministic and statistical norms differ, with a critical PDF-sign erratum.

Additional comparator: [korakitis2026fastqjl](../papers/2026-korakitis-fast-qjl.md) — Fast Gaussian-compatible sketches; dependent rows and dimension restrictions require separate hardware-size checks.

Additional comparator: [benbasat2026turboquanteden](../papers/2026-ben-basat-turboquant-eden-comparison.md) — Scale and residual-estimator comparisons supply stronger controls; reported accuracy does not establish hardware dominance.

Additional comparator: [vargaftik2022eden](../papers/2022-vargaftik-eden.md) — Established live rescaling and rotated quantization; sender independence and exact-scale assumptions limit transfer.

Additional comparator: [cohen2015multiobjective](../papers/2015-cohen-multiobjective-sampling.md) — Known coordinated max-envelope sampling and ForEach/ForAll distinctions; sample size is not physical tile cost.

Additional comparator: [li2026certifiedsparse](../papers/2026-li-certified-sparse-attention.md) — Certified nested sampling already shares GQA scans; retained originals, scan floor and physical packing remain costs.

Additional comparator: [doshi2010functional](../papers/2010-doshi-functional-compression.md) — Established function-preserving coding foundation; distinguish asymptotic rates from fixed-width hardware contracts.

Additional comparator: [gao2026vabft](../papers/2026-gao-v-abft.md) — Adaptive checksum thresholds with calibration and statistical assumptions; distinguish variance bounds from certificates.

Additional comparator: [shi2026quake](../papers/2026-shi-quake.md) — History-based filtering with calibrated statistics; distinguish model-conditional estimation from execution guarantees.

Additional technical disclosure: [activation prediction](../papers/2022-chong-activation-prediction.md) — Compare mode signaling and reconstruction service; disclosure is not measured energy.

Additional comparator: [HAWC](../papers/2022-xie-hawc.md) — Synthetic layer errors do not establish end-to-end generative quality.

Additional comparator: [chou1985dbmin](../papers/1985-chou-dbmin-buffer-management.md) — Known MRU scan control prevents a weak cyclic-weight baseline.

Additional mathematical comparator: [conway1982latticedecoding](../papers/1982-conway-sloane-lattice-decoding.md) — Known D_n parity correction and coset decoding; a transformed coefficient box needs separate bounded checks.

Additional comparator: [choi2018jointwinograd](../papers/2018-choi-joint-spatial-winograd.md) — One compressed model for spatial and Winograd deployment; joint regularization, codebook fine-tuning and domain-specific pruning are preparation costs.

Additional comparator: [knuth1995twoway](../papers/1995-knuth-two-way-rounding.md) — Known floor/ceil rounding preserving two ordered sets of partial sums; bounded filter rounding is a reuse of established mathematics.

Additional comparator: [QuaRot](../papers/2024-ashkboos-quarot.md) — Check the transform axis, affine parameters and physical cost of the unfused operations.

Additional comparator: [Precompression Quality-Control Algorithm for JPEG 2000](../papers/2006-chang-precompression-quality.md) — Predicting truncation before entropy coding separates saved downstream work from estimator error and buffering.

Additional comparator: [Efficient Rate Control for JPEG-2000](../papers/2006-yu-jpeg2000-rate-control.md) — Greedy marginal allocation and integrated coding expose search, discarded-work and buffering costs.

Additional comparator: [Sparse quantization neural network coding mode identification method and system](../papers/2021-zhou-bit-bottleneck-patent.md) — Training-derived sparse bit coefficients with disclosed accelerator integration; distinguish prepared masks from live mode selection.

Additional comparator: [FRI-MxMoE](../papers/2026-qi-fri-mxmoe.md) — Sparse calibrated error/cost interpolation and dual-price allocation; offline preparation, live decisions and discrete optimality require separate evidence.

Additional comparator: [feinberg2018scientific](../papers/2018-feinberg-memristive-scientific.md) — Crossbar complement recovery, precision scheduling and modeled ADC limits; no digital-bus energy transfer.

Additional comparator: [li2020operandshamming](../papers/2020-li-operands-hamming.md) — Prepared channel ordering/clustering and HD-aware training; 8×8 input-stationary post-layout scope.

Additional comparator: [foreland2026streamattention](../papers/2026-foreland-streamattention.md) — Author-listed systolic attention workshop comparator; full method inaccessible and unread.

Additional comparator: [anonymous2026attentionsigmadelta](../papers/2026-anonymous-attention-sigma-delta.md) — Disclosure abstract: fixed-scale tile quantization and tile-shaped error feedback; proof unread.

Additional comparator: [zhang2025sageattention2](../papers/2025-zhang-sageattention2.md) — Runtime INT4/FP8 attention, instruction-layout quantization and separate FP32 accumulation.

Additional comparator: [SystolicAttention](../papers/2025-lin-systolicattention.md) — Fused array-native attention avoids matrix/vector exchanges; its RTL, synthesis and CUDA numerical checks have distinct scopes.

Additional comparator: [Multi-Level Packing](../papers/2023-zhao-multilevel-packing.md) — Array/head packing and memory-constrained stage partition are established hardware techniques.

Additional comparator: [BitSys](../papers/2026-liu-bitsys.md) — Runtime precision/channel configuration requires explicit accumulator and output-interface accounting.

Additional comparator: [Bélády replacement analysis](../papers/1966-belady-replacement.md) — Known future-reference bounds strengthen fixed-loop operand-residency baselines.

Additional comparator: [Linearly Compressed Pages](../papers/2013-pekhimenko-lcp.md) — Fixed slots, exception pools, cached metadata and overflow handling are established memory-system mechanisms.

Additional technical disclosures: [lossless hardware compression](../papers/2025-subramanian-lossless-hardware-compression.md) and [partial-sum compression](../papers/2024-li-partial-sum-compression.md). Treat these as technical prior art, not measured implementations.

Additional comparator: [ZFPe](../papers/2022-lim-zfpe.md) — FPGA activation compression and burst arbitration.

Additional comparator: [Efficient Quantization Training with Stochastic Rounding via Structured Subspace Randomness](../papers/2026-wang-s3r.md) — Training shares per-token thresholds and corrects realized mean error; RNG/VPU costs and induced covariance matter.

Additional comparator: [Stochastic Rounding in Low-Precision Transformer Inference: A Variable-Precision Emulation Study of a Small GPT-2](../papers/2026-chatelain-rounding-inference.md) — Site-dependent rounding in CPU arithmetic emulation; operand quantization, reduction order and final quality require separate controls.

Additional comparator: [The AetherFloat Family: Block-Scale-Free Quad-Radix Floating-Point Architectures for AI Accelerators](../papers/2026-morisaki-aetherfloat.md) — Preprint proposes custom formats and shared training RNG; deterministic inference and limited synthesis/QAT evidence require separate interpretation.

Additional comparator: [Sound Mixed Fixed-Point Quantization of Neural Networks](../papers/2023-lohar-sound-fixed-point.md) — Offline MILP and interval ranges produce error-bounded fixed-point networks; target arithmetic is part of the proof.

Additional comparator: [AWS Neuron: fused AdaLN, gated residual and FP8 quantization](../papers/2026-aws-adaln-quant.md) — Trainium fused gated residual/norm and live row FP8 packing; separate BF16 residual and explicit scale tail.

Additional comparator: [A tail inequality for quadratic forms of subgaussian random vectors](../papers/2012-hsu-quadratic-tail.md) — Known subgaussian quadratic-form tail bounds; explicit probability assumptions for randomized numerical controls.

Additional comparator: [TMPDiff](../papers/2026-lewandowski-tmpdiff.md) — Offline calibrated temporal precision schedules, additive-error approximation and adaptive bisection search.

Additional comparator: [6Bit-Diffusion](../papers/2026-su-sixbit-diffusion.md) — Calibrated previous-block-change predictor, live NVFP4/INT8 routing, outlier refresh and residual caching.

Additional comparator: [AutoEMatic](../papers/2026-ramachandran-autoematic.md).

Reviewed: **2026-11-09**. Four new full-text focused notes and shared modeling
and energy-measurement evidence. This review proposes an evaluation approach;
it does not implement an engine or establish energy savings.

## Main conclusion

Keep numerical validity, hardware cost estimation, and measured performance as
separate results connected by a defined execution contract. Portable software
can evaluate an algorithm intended for autonomous hardware decisions without
requiring the final chip simulator during early research.

## Relevant evidence

[TVM](../papers/2018-chen-tvm.md) provides a precedent for separating computation,
schedules, and target tensor primitives. It motivates an extensible boundary,
not a requirement to reproduce a complete compiler.

[MLPerf Inference](../papers/2020-reddi-mlperf-inference.md) motivates fixed
workload scenarios and explicit task-quality acceptance.
[MLPerf Power](../papers/2025-tschand-mlperf-power.md) supplies measurement
methodology; its historical paper must not substitute for current rules.

[Timeloop](../papers/2019-parashar-timeloop.md),
[Accelergy](../papers/2019-wu-accelergy.md), and
[Sparseloop](../papers/2022-wu-sparseloop.md) support mapping/action-based cost
analysis. [SCALE-Sim v3](../papers/2025-raj-scale-sim-v3.md) illustrates the
additional effects of memory timing and layouts. Validation remains specific
to the configurations actually checked.

## Minimal portable runtime

Begin with one complete reference model and one replaceable operation path.
Use an established framework for loading and unchanged operators if useful;
a new graph compiler and every operator are not prerequisites.

The reusable engine should own tensor/layout contracts, finite execution
blocks, numerical formats, accumulation, generic policy state, and event
reporting. Model names, datasets, task metrics, and PhD hypotheses do not belong
in that layer. Model-specific adapters and reproducible runs belong in the
experiments repository; scientific interpretation stays in this repository.

Specify the contract before optimizing the implementation:

- physical block dimensions per supported mode and edge/padding behavior;
- statistics and quantization groups, with their relationship to those blocks;
- rounding, clipping, scale representation, rescaling, and accumulation order;
- observation timing, controller state/reset rules, initialization, and fallback;
- unsupported-operator handling and the boundary of the modeled hardware path.

The policy must alter operands used by downstream computation. Tests of a
finite block and partial sums should establish arithmetic semantics before
full-model task evaluation. A reference forward pass may be an offline
comparison, but its values cannot silently inform the runtime policy.

## Evidence ladder

| Stage | Question answered | Limitation |
|---|---|---|
| Full-model numerical emulation | Does the intervention preserve task quality? | Host runtime is not target-chip latency |
| Mapping and action counts | Which operations and transfers are required? | Counts alone do not establish joules |
| Characterized cost model | Is the estimated trade-off promising? | Accuracy depends on components and scheduling assumptions |
| Selected detailed validation | Does the proposed mechanism survive realistic timing/control? | Covers the cases actually validated |
| Physical measurement, where available | What energy was consumed within the stated boundary? | Another device does not directly measure the proposed chip |

Detailed programming of the user's chip simulator belongs at the final
validation stage for a selected mechanism. Public tools are methodological
references or optional cross-checks, not additional mandatory implementations.

## Count the mechanism, not just saved MACs

Record issued blocks and useful work separately. Include physical padding,
feeder/im2col actions, conversions, scale/state traffic, detection, metadata,
exception handling, retained buffers, and replay. Define where compression
occurs: conversion near the array cannot save upstream transfers already made.

Do not estimate latency by summing all component times if execution overlaps;
do not assume overlap when a dependency forces serialization. Account for
array fill/drain, bandwidth, mode changes, and finite queues at an appropriate
model fidelity. An average sparse density may miss correlations and imbalance.

Use action energy coefficients with their provenance and characterize new
components when necessary. Report sensitivity to uncertain coefficients,
bandwidth, and overhead. Compare policies on the same hardware, and distinguish
that comparison from a redesign with different area or throughput resources.

## Measurement and reproducibility

[Pro-Active Inference](../papers/2026-wu-pro-active-inference.md) already combines
without-replacement finite-pool sampling with online predictor updates. Its
finite unbiasedness and asymptotic confidence intervals have different scopes.

[Prediction-powered active testing](../papers/2026-ashouritaklimi-prediction-powered-active-testing.md)
already treats finite-pool residualized risk estimation with adaptive acquisition.
Its fixed-coefficient unbiasedness does not establish finite-budget coverage;
neither statistical property establishes a legal simulator reference action.

[Active statistical inference](../papers/2024-zrnic-active-statistical-inference.md)
already combines cheap predictions, adaptively purchased labels and explicit
residual correction. Appendix C includes nonasymptotic time-uniform bounded-mean
inference. For a simulator comparison, the purchased label must actually match
the declared faithful execution; an exact local operation on changed inputs
does not supply a full faithful score. Statistical sampling and semantic replay
are separate obligations.

[Anytime prediction-powered inference](../papers/2025-kilian-anytime-prediction-powered.md)
adds control-variate confidence sequences, but its inspected general PPI
guarantees are asymptotic. Do not equate them with a finite-budget guarantee
from the first reference query. The active-inference bounded-mean extension
above is a separate, already available comparator.

For real execution, state the measured system boundary, interval, warmup,
synchronization, batching, concurrency, power settings, and repetitions.
Integrate valid power samples over the stated interval or use appropriate
energy counters. Preserve raw samples and elapsed times.

[GPU-sensor analysis](../papers/2024-yang-power-measurements.md) and the
[ML.ENERGY benchmark](../papers/2025-chung-ml-energy-benchmark.md) provide
additional measurement context. Neither TDP nor a faster fake-quantization
implementation demonstrates energy savings for a proposed accelerator.

Keep a small run configuration with resolved engine/experiment revisions,
checkpoint and input identities, preprocessing, seeds, policy parameters,
hardware description, cost coefficients, evaluator version, and environment.
Preserve raw outputs and scripts that regenerate summaries. A central research
milestone can pin the nested code revisions; routine code commits need no
central submodule update. Git history alone does not preserve external model
and dataset contents, so record stable versions and content identifiers.

## First experiment, proposed rather than implemented

Compare a fixed calibrated activation policy, a current-block range baseline
with its buffering/prepass charged, and one causal history-based policy.
Hold weight handling, supported formats, mapping, and quality requirements
fixed. Use the complete adapted forward trajectory and held-out task evaluation
from [topic 13](13-end-to-end-quality.md).

Measure quality first, then estimate the hardware cost of acceptable candidates.
Record failures and include fallback in the totals. Add sparsity, low-rank
execution, or broader model coverage only as separate, justified experiments.

## Cost of observing a matrix product

Supplement reviewed **2026-11-15**. [Slalom](../papers/2019-tramer-slalom.md)
distinguishes preprocessing from online projected verification.
[SProbe](../papers/2026-napolean-sprobe.md) contrasts trailing verification,
which rereads matrix data, with fused checksums. Their verification goals
and arithmetic differ, but both reinforce the need to count observation
traffic and auxiliary computation rather than treating them as free.

## CUDA execution and comparison sources

Supplement reviewed **2026-11-15**. [CUTLASS](../papers/2026-nvidia-cutlass-kernels.md)
provides source-level kernel building blocks; [PyTorch operator integration](../papers/2026-pytorch-custom-cuda-operators.md)
connects custom execution to full models; [cuBLASLt](../papers/2026-nvidia-cublaslt-reference.md)
provides a separate library comparator. Match arithmetic settings and include
layout/workspace costs. Kernel speed, semantic fidelity and target-accelerator
energy are distinct evaluation quantities.

[CUDA component archives](../papers/2026-nvidia-cuda-redistributables.md)
provide versioned compiler/runtime inputs. Record these alongside Python
dependencies, source revisions and GPU architectures; a driver version alone
does not identify the compiler used for a native kernel.

## Architecture references for component scaling

Supplement reviewed **2026-11-22**. [Mistral 7B](../papers/2023-jiang-mistral-7b.md)
and [Llama 3](../papers/2024-dubey-llama-3.md) provide versioned dimensions
for defining reduced components. Preserve or explicitly vary hidden/FFN
ratios, head dimensions, query/key-value head ratios and attention rules.
Specify output-head size independently: the papers use different vocabularies.
A reduced initialized block tests a numerical mechanism, not the quality of
the trained source model.

Llama 3's FP8 evaluation also shows why a standard aggregate benchmark alone
can miss rare response failures. Dynamic-scaling experiments should report
their actual scaling restrictions and output-quality checks; architecture
similarity does not transfer numerical tolerances or energy claims.

## Component-energy attribution

Supplement reviewed **2026-11-22**. [CLEAR](../papers/2026-jain-clear-transformer-energy.md)
replays saved inputs to overcome coarse GPU energy-sensor timing. Repetitions
can alter caches, clocks and launch amortization, so validate against complete
model invocations and the actual fused baseline. Its language-model findings
are not direct ViT/DiT energy measurements.

[Diffusion energy scaling](../papers/2026-iyengar-diffusion-energy-scaling.md)
fits complete-run idle-subtracted GPU energy; its FLOP decomposition does not
isolate stage energy. Combine physical observations with mapping/action counts
rather than turning latency or FLOP percentages into joule percentages.
See [topic 01](01-inference-energy.md) for the vision/diffusion evidence split.

## Search and limits

Primary web searches on **2026-11-09** covered TVM, MLPerf Inference, MLPerf
Power, and SCALE-Sim v3. Full texts were examined for the sections recorded in
their notes; versions are pinned there. Current
[MLCommons inference documentation](https://mlcommons.org/benchmarks/inference-datacenter/)
was checked for its full-system measurement boundary.

This targeted review does not select a complete software stack or claim that
an existing simulator models our controller. No runtime, neural-network
experiment, hardware simulation, or energy measurement was executed here.

## Architecture-specific evaluation boundaries

Supplement reviewed **2026-11-22** from primary architecture descriptions and
checkpoint documentation, with reading depth recorded per source.

- [SigLIP 2](../papers/2025-tschannen-siglip2.md): distinguish the vision tower from the full image/text system and preserve the final classification/retrieval protocol.
- [Sana](../papers/2024-xie-sana.md): linear attention and depthwise Mix-FFN invalidate a conventional quadratic-attention/two-linear-MLP accounting shortcut.
- [PixArt-Sigma](../papers/2024-chen-pixart-sigma.md): query and key/value token lengths can differ; inspect the actual checkpoint's compression configuration.
- [Qwen-Image](../papers/2025-wu-qwen-image.md): weight bytes alone do not establish peak memory; generator size and full pipeline costs differ.

Freeze checkpoint revision, configuration, preprocessing, precision and execution
path before a hypothesis test. Separate uninstrumented timing from activation
inspection; changing fusion, offload or conditioning reuse changes the measured
system. Architecture descriptions do not establish approximation headroom or
energy savings, and no model run was performed in this review.

## Arithmetic and quality validation boundaries

Supplement reviewed **2026-11-23**. [MIAO](../papers/2026-wong-miao.md) combines
synthesis-based hardware estimates, an accuracy predictor and bit-exact
end-to-end candidate evaluation. This is stronger implementation evidence
than counting useful MACs, but remains tied to its declared architecture and
calibration/search procedure. [FnRR boundaries](../papers/2026-he-bfp-accumulation-boundary.md)
is another accumulation/hardware comparator whose complete assumptions await
full-text review.

[Kernel Contracts](../papers/2026-veit-kernel-contracts.md) motivates recording
a reference oracle and tolerance separately from the measurement protocol.
Its checker measurements do not establish a controller's energy or a full
network guarantee. Preserve the distinction between fixed-input local replay,
accumulated DAG discrepancy and task-level quality, especially when changing
block order, accumulator width or the number of rounding points.

## Current model families and preserved per-model evidence

Supplement reviewed **2026-11-23**. [DINOv3](../papers/2025-simeoni-dinov3.md)
requires distinguishing a feature backbone from its downstream evaluation head.
[SANA-Sprint](../papers/2025-chen-sana-sprint.md) separates text encoding,
few-step denoising and decoding. [ConvNeXt V2](../papers/2023-woo-convnext-v2.md)
provides a depthwise/channel-mixing control rather than a dense-convolution
surrogate. Preserve pinned checkpoints, input conditions, complete operator
profiles and numerical measurements for each model, including unfavorable
results. Shape-only MAC profiles and task-quality runs are different evidence.

## Full text-to-image scope

Supplement reviewed **2026-11-23**. [DC-AE](../papers/2025-chen-dc-ae.md)
keeps a neural image decoder outside the latent denoiser; its compression
choice changes the arithmetic balance. [Gemma2](../papers/2024-gemma-team-gemma2.md)
can serve as a full-sequence prompt encoder without an executed LM head.
A complete request profile must state text-encoding calls, denoising steps,
classifier-free/guidance-embedding behavior and image-decoding calls. Cold and
cached-prompt requests differ. Denoiser-only MAC shares cannot be generalized
to whole-pipeline energy. Preserve component configurations and independent
count checks; embedding lookup and masked-kernel behavior need separate accounting.

## Upsampling without explicit expanded tensors

Supplement reviewed **2026-11-23**. [Colbert et al.](../papers/2021-colbert-upsampling.md)
already fold nearest-neighbor duplication into prepared weights, reducing2x
resize-plus3x3 arithmetic to4/9 of its original dense MAC count. This is a
baseline, not a new decomposition. [Sestito et al.](../papers/2021-sestito-flexible-convolution.md)
provide a distinct online remapping implementation for zero-insertion transposed
convolution. Check border/phase ordering, numerical formats, array utilization,
weight growth and buffering; modeled energy is not target-chip measurement.

## Numerical research tools and testing protocols

Supplement reviewed **2026-11-24**. [QPyTorch](../papers/2019-zhang-qpytorch.md)
and [Arbitor](../papers/2023-jiang-arbitor.md) already support portable numerical
emulation, with different accumulator granularity. [INT-FP-QSim](../papers/2023-nair-int-fp-qsim.md)
adds a model/format comparison baseline (abstract-only here).
[QAPPA2017](../papers/2017-moreau-qappa.md) and the distinct
[QAPPA2022](../papers/2022-inci-qappa.md) address quality/energy or quantization-aware
PPA exploration. [NNSmith](../papers/2023-liu-nnsmith.md) and
[DiverGet](../papers/2022-yahmed-diverget.md) establish generated/differential tests
and quantization-robustness search. A new tool is not automatically a new method.
Compare arithmetic boundaries, causal decisions/state, acceptable approximation,
cost characterization and scientific findings. Full-method dependencies are
marked in each record; this map is not an exhaustive novelty verdict.

Focused follow-up **2026-11-24**: [DiverGet](../papers/2022-yahmed-diverget.md)
is now read in Sections4.1–4.4 and5.1. Its search objectives include output
Jensen–Shannon divergence and coverage-signature differences, using
hyperspectral-domain transformations and TensorFlow Lite PTQ/QAT subjects.
Do not describe this as merely random noise testing.

For numerical-validation comparisons, state which claims are actually tested:

| Comparison axis | Evidence to inspect |
|---|---|
| Arithmetic fidelity | Primitive rounding, accumulation boundaries, exceptional values and reference semantics |
| Adaptive decisions | Information deadline, actual decisions, prior state and reset behavior |
| Counterfactual interpretation | Fixed versus recomputed configuration, changed future trajectories and interaction terms |
| Model outcome | Complete execution, task/fidelity metric, strong controls and independent input scope |
| Cost validity | Activity counts, characterized coefficients, uncertainty and unmodified-work denominator |

The inspected DiverGet protocol does not report the same live/frozen controller
intervention as the decoder diagnostics. This narrow comparison does not prove
absence from all prior work. General custom arithmetic emulators may be
extensible; lack of a reported experiment is not lack of implementation capability.

## Existing analysis of unstable numerical decisions

Focused primary-source follow-up **2026-11-24**: [FLUCTUAT](../papers/2013-goubault-fluctuat-unstable-tests.md)
already separates round-off effects from discontinuity caused by different
branches. [Titolo et al. 2018](../papers/2018-titolo-eliminating-unstable-tests.md)
and [2020](../papers/2020-titolo-test-stable-code.md) give sound guarded execution
and verified code generation, rather than merely observing that rounding can
change a decision. Margin checks and selective escalation must be compared
with this prior art; their generic principle is not a new contribution.

A finite-precision neural experiment can ask a different empirical question:
which decisions and state matter for comparing candidate optimizations, and
when does a cheaper implementation preserve the comparison? It must still
justify its bounds, intervention, acceptance criterion and input scope. An
observed perturbation envelope is diagnostic evidence, not a universal
certificate; unchanged decisions alone do not certify unchanged output codes
or task quality.

Focused follow-up **2026-11-24**: [NNSmith](../papers/2023-liu-nnsmith.md)
Sections2.3,3 and4 distinguish graph/type validity from numerical validity.
Its gradient search avoids exceptional intermediates even when downstream
operators would hide them. Any comparison against this baseline must preserve
that distinction; naive random-tensor testing is not representative of NNSmith.

## Selective numerical reference execution

Focused comparison **2026-11-24**: [Ziv rounding tests](../papers/2013-dinechin-ziv-test.md)
already address accepting a cheaper approximation when output rounding is
determined. [TFApprox](../papers/2020-vaverka-tfapprox.md) already accelerates
nonstandard arithmetic emulation on GPUs. [Brower et al.](../papers/2026-brower-emulation-guarantees.md)
select accurate-emulation precision using operand-dependent estimates computed
with low-precision products. [Ozaki/Koizumi2025](../papers/2025-ozaki-fma-matmul.md)
and [2026](../papers/2026-ozaki-fma-gemm.md) provide accurate-FMA comparators.

Distinguish exact-real accuracy, reproducible finite-operation order, observed
BF16 outputs, adaptive decisions/state and actual reference-execution cost.
These are different specifications. Sparse fallback must compete with a useful
full GPU reference, including bounds, compaction, data movement and conversions.
A different specification alone is not a novelty result.

The pinned [Inductor source](../papers/2026-pytorch-inductor-precision-casts.md)
explains why fused code can eliminate intermediate precision truncations.
Validate the numerical guard itself after compilation, not just its real-valued
formula or the final model's tensor error. Per-record reading scopes remain
explicit; abstracts do not establish complete implementation capabilities.

## Frozen-feature task checks

Supplement **2026-11-24**. [CIFAR100 documentation](../papers/2009-krizhevsky-cifar.md)
provides fixed train/test classes and archive identity for a frozen-feature
recognition check. Keep the labeled reference gallery strictly in the evaluator.
Record preprocessing, balanced selections, neighbor/vote ties and independent
query allocations. Descriptor MSE, constructed kNN accuracy and an official
model benchmark are distinct evidence; none is an ASIC energy measurement.
## Implicit-padding and implementation baselines

[Yan et al.2020](../papers/2020-yan-batched-winograd.md) makes layout,
register and padding overhead explicit. Known boundary zeros must be
separated from data sparsity when evaluating compressed activation sources.


## Bitwise contract and fusion probes

Reviewed **2026-12-01**. The [vLLM-Omni guide](../papers/2026-vllm-wan-vae-fastpath.md) distinguishes lossless and changed-accumulation paths and validates SiLU fusion on the active toolkit. Preserve explicit layout, chunking and rounding references.

Reviewed **2026-12-01**. [Sketching the Error, Not the Product: Post Hoc Fault Recovery for Half Precision GPU Matrix Multiplication](../papers/2026-napolean-fp-sketch.md): projected numerical observers require explicit noise assumptions and complete runtime cost accounting.

Reviewed **2026-12-01**. [On the Robustness of Sparse Randomized Sketching to FP16 Rounding on GPUs](../papers/2026-jeendgar-sparse-sketch-rounding.md): projected numerical observers require explicit noise assumptions and complete runtime cost accounting.

Reviewed **2026-12-02**. [elarar2025mixedaccumulation](../papers/2025-el-arar-mixed-accumulation.md): Low-precision first pass, output-based sensitivity estimates and selective higher-precision recomputation already exist.

Reviewed **2026-12-02**. [lam2020precisionbatching](../papers/2020-lam-precision-batching.md): Runtime-selectable bit-plane execution with offline precision search; no autonomous current-block error controller.


## Searching for Winograd-aware Quantized Networks — 2026-12-02

[Canonical review](../papers/2020-fernandez-marques-winas.md). Prepared Winograd-aware precision/tile/algorithm search; transform overhead and static selection are established. Keep original preparation, error source and cost scope explicit before transferring conclusions.


## A Bootstrap Method for Error Estimation in Randomized Matrix Multiplication — 2026-12-02

[Canonical review](../papers/2019-lopes-bootstrap-matrix-error.md). Input-specific statistical error/cost estimation; confidence and bootstrap costs require explicit assumptions. Keep original preparation, error source and cost scope explicit before transferring conclusions.

## BOPs and FPGA synthesis have limited scope

[SFC](../papers/2024-he-symbolic-fourier-convolution.md), reviewed 2026-12-02. Transform-inclusive BOPs and synthesis comparisons across different devices and precisions are useful evidence, but do not determine energy on another fixed matrix-array interface.

## Network–policy interaction

[Frank and Ardis](../papers/2025-frank-catastrophic-dynamic-ptq.md): trained per-example policies under a summed-width constraint; distinguish that budget from energy.

- [`gui2026airwino`](../papers/2026-gui-airwino.md): Indexed primary excerpts describe 2D/3D ARMv8 Winograd; full method and target-hardware transfer remain unreviewed.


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

## Randomness quantity and rounding contracts

[Fitzgibbon and Felix](../papers/2025-fitzgibbon-few-bit-stochastic-rounding.md) and
[Lumbroso](../papers/2013-lumbroso-random-bit-sampling.md): see the canonical reviews.

- [SplitZip: Ultra Fast Lossless KV Compression for Disaggregated LLM Serving](../papers/2026-guo-splitzip.md): see the canonical review and its comparison limits (reviewed2026-12-04).

- [PlaneZip: Lossless Bit-Plane Compression of Training Activations Offloaded over PCIe](../papers/2026-gu-planezip.md): see the canonical review and its comparison limits (reviewed2026-12-04).

- [Base-Delta-Immediate compression](../papers/2012-pekhimenko-bdi.md): base-relative coding and reconstruction latency are established; see the canonical review (2026-12-04).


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

[ActNN](../papers/2021-chen-actnn.md): see the canonical review for runtime allocation, activation lifetime and training-versus-inference limits.

- [`lan2017winograd3dgpu`](../papers/2017-lan-winograd-3d-gpu.md): Established tensor-product3D transforms, separate-coordinate matrix products and inverse-transform overhead; GPU timing is not target-array cost.

- [`qin2025lowrankwinograd`](../papers/2025-qin-low-rank-winograd-3d.md): Final2025letter plus supplement combine trained low-rank3D Winograd updates, coordinate-column sparsity and compact ARM inference. Do not equate arithmetic-reduction ratios with hardware cycles.

- [`seo2024versa`](../papers/2024-seo-versa.md): Intermediate output paths and buffered subarrays support sparse/dense execution, with condensed weights and software output restoration. Charge preparation, buffering and partial accumulation.

- [`sanchezflores2024systolicenergy`](../papers/2024-sanchez-flores-systolic-energy.md): FP16/INT16 FPGA comparison with CPU quantization, selectable partial-sum narrowing and explicit PMBus measurement. Arithmetic type, storage width and current-range control are distinct.

[krishna2026zerodspwavelet](../papers/2026-krishna-zero-dsp-wavelet.md): Multiplier-free LL frontend; same-flow AvgPool and arithmetic replay expose transfer limits. Reading scope and limits are in the canonical review.

[Input-dependent IDWT1998](../papers/1998-fernandez-input-dependent-idwt.md): inverse zero skipping is established; bitmap, buffering and output service remain costs.

[shi2026hatq](../papers/2026-shi-hatq.md): Folded transform normalization; distinguish live PTQ ranges, prepared strategies and deployment overhead.

[marchand2001haarhardware](../papers/2001-marchand-haar-hardware.md): Pipelined Haar cells and cheap dyadic normalization are established technical mechanisms.

[gao2023dpacs](../papers/2023-gao-dpacs.md): Hardware-aware live pruning and sparse dataflow; abstract-level review, not a cheap-controller implementation proof. Access and transfer limits are in the canonical review.

[buratti2026trewa](../papers/2026-buratti-trewa.md): Live attention-entropy-guided wavelet token reduction; distinguish batch-dependent policy from local matrix-input coding. Access and transfer limits are in the canonical review.

[urban2026approximatehaar](../papers/2026-urban-approximate-haar.md): Approximate-add/subtract Haar hardware; public abstract/intro scope, no transferred quality or energy numbers. Access and transfer limits are in the canonical review.

[batcher1968sorting](../papers/1968-batcher-sorting-networks.md): Static comparator networks for bounded statistics ordering; compare width, routing and state, not only node count. See the canonical review for reading scope and transfer limits.

[valsalam2013sorting](../papers/2013-valsalam-sorting-networks.md): Comparator-count minimization and historical stronger small-network controls; no current optimum or device-PPA claim. See the canonical review for reading scope and transfer limits.

[yang2019dasnet](../papers/2019-yang-dasnet.md): Energy-ranked live activation masks and quantized deployment are existing mechanisms; rate preparation, finetuning, matrix-axis and ranking costs remain explicit.

[inayat2021cpafactored](../papers/2021-inayat-cpa-gemmini.md): Factored carry/rounding logic trades PE arithmetic against doubled carry-save state and migration registers. Scope/assumptions are in the canonical review.

[wang2026mfsa](../papers/2026-wang-mfsa.md): Shared multi-format dot-product PEs and live block-scale rebasing; separate arithmetic support from autonomous statistics/policy. Scope/assumptions are in the canonical review.

[solimine2026precisionmemory](../papers/2026-solimine-precision-memory.md): Precision-dependent bandwidth, packing and SRAM skew layout can change the ranking of compute-array architectures. Scope/assumptions are in the canonical review.

[StyleGAN2](../papers/2020-karras-stylegan2.md): Moving input-dependent channel gains between activations and weights is established and implemented; current integer weight recoding, context reuse and programming require a separate comparison (reviewed2026-12-04).

[FlashNorm: Fast Normalization for Transformers](../papers/2024-graef-flashnorm.md): Known norm-weight folding, deferred row scaling and bias/centering handling; distinguish finite-precision and graph eligibility. Reading scope and limits are in the canonical review (2026-12-04).

[OrbitQuant: Data-Agnostic Quantization for Image and Video Diffusion Transformers](../papers/2026-lee-orbitquant.md): Calibration-free normalized/rotated codebooks with live token norms; reported products dequantize to BF16, and dynamic AdaLN has a separate path. Reading scope and limits are in the canonical review (2026-12-04).

[When Double Rounding is Correct](../papers/2026-saiki-correct-double-rounding.md): Mechanized rerounding conditions and format inference; distinguish query carriers from general simulation. Reading scope and transfer limits are in the canonical review (2026-12-05).

[Gaussian Error Linear Units (GELUs)](../papers/2016-hendrycks-gelu.md): Exact activation definition versus approximations; source-range contracts require separate rounding and graph checks. Scope and inspected sections are recorded in the canonical review (2026-12-05).

[Rethinking Asymmetric Quantization: Hidden Symmetry in Vision Model Weights](../papers/2026-mori-dasq.md): Dense/additive sparse weight quantization and FPGA evaluation are existing; distinguish prepared outliers from live source routing. Reading scope and limits are in the canonical review (2026-12-05).

[Hardware-Friendly Quantization via Outlier Scaling in Convolution-Attention-Based Hybrid Networks](../papers/2025-kim-hybrid-outlier-scaling.md): Abstract-level hybrid vision PTQ/outlier scaling and objective-based power-of-two approximation comparator; runtime implementation unread. Reading scope and limits are in the canonical review (2026-12-05).

[Bell–Garland sparse vector kernels](../papers/2008-bell-garland-spmv.md): ELL/HYB padding and gather costs are established; transfer limits are explicit (2026-12-05).

- [ProgressiveNN](../papers/2021-suzuki-progressivenn.md): distinguish prepared entropy control from local certified refinement.

- [BitFair](../papers/2026-li-bitfair.md): trained ReLU-zero prediction; post-layout evidence, not fabricated-silicon measurements.

- [Adaptive Ozaki](../papers/2026-carson-ma-adaptive-ozaki.md): established bound-driven splitting; see comparison limits.

- [Ozaki posterior validation](../papers/2016-ozaki-posteriori-validation.md): abstract-level numerical exactness prior.

- [PhotoFourier](../papers/2023-li-photofourier.md): established pre-ADC accumulation; model-specific conversion costs.

- [Optical Winograd disclosure](../papers/2023-mehrabian-optical-winograd-disclosure.md): inverse before ADC already described.

- [li2021lowino](../papers/2021-li-lowino.md): Calibrated materialized-T and fused conversion baseline.

- [rojkov2026gainranging](../papers/2026-rojkov-gain-ranging-mac.md): Live exponent normalization and modeled conversion costs.

- [hong2025adaptiveadc](../papers/2025-hong-adaptive-adc.md): Software Lloyd–Max preparation, programmed thresholds and paired-ADC boundary refinement; no current-block update loop demonstrated.


## Automatic assignment and its interaction boundary — 2026-12-06

[NVIDIA AutoQuantize](../papers/2026-nvidia-autoquantize.md) prepares assignments
using gradient-weighted output errors and an effective-weight-bit ILP budget.
It explicitly identifies joint quantization effects and hardware costs as open
extensions. Distinguish this calibrated search from cheap current-row control;
its score and bit budget are not universal accuracy or physical-energy bounds.

- [GAMP](../papers/2026-shafi-gamp.md): offline guided-output activation allocation; distinguish gap-only, branch-wise and final guided metrics, and test actual fixed-width controls.

Additional comparator: [Stochastic precision](../papers/2026-jin-stochastic-adaptive-quantizer.md).

Additional comparator: [zou2026mixfp4](../papers/2026-zou-mixfp4.md).

Additional comparator: [jang2025blockdialect](../papers/2025-jang-blockdialect.md).


## Joint retention and recomputation comparator — 2026-12-06

See [LoopTree](../papers/2024-gilbert-looptree.md). Treat live numeric policies
and finite-bank service as explicit additional obligations.


## Padding as a same-precision layout control — 2026-12-06

See [CUDA shared-memory padding](../papers/2026-nvidia-shared-memory-padding.md).
Separate layout-induced conflict changes from numeric-format effects.

- Reviewed2026-12-06: [Colbert2023](../papers/2023-colbert-upsampling-thesis.md), Sections6.4.2/6.5.1. Established unexpanded-source/resize-folding comparator; perfect-overlap GPU cost assumptions do not establish finite-array service or energy.

- Refreshed2026-12-06: [`sglang2026vaewinograd`](../papers/2026-sglang-video-vae-winograd.md): pinned video-VAE spatial F2/F4 source uses FP16 packing, cached filters and guarded causal reuse. Compare intermediate storage and quality fallback; no producer-grid INT or target-energy result is established.

- Refreshed2026-12-06: [`abati2023resq`](../papers/2023-abati-resq.md), equations9–11 and Appendix8: current norm-surrogate selection avoids candidate receiving convolutions, with calibrated quantizers and adjacent-precision stopping. Fixed-precision Snapdragon-NPU simulation is additional hardware evidence, not a measured cost for another window controller.

- Reviewed2026-12-06: [`reed2022torchfx`](../papers/2022-reed-torch-fx.md): established graph rewriting infrastructure; visible users do not prove general alias safety or physical memory savings.

- [`rouhani2023microexponents`](../papers/2023-rouhani-shared-microexponents.md): Hardware-selected two-level exponents and modified dot reductions; calibration-free casting already exists.

- [`amd2026twolevel`](../papers/2026-amd-quark-two-level.md): Documented live block/pair exponent selection and explicit metadata; software emulation is not native integer-array support.

- [`nvidia2026ptxreciprocal`](../papers/2026-nvidia-ptx-reciprocal.md): Explicit reciprocal rounding/FTZ contracts; virtual ISA operations do not establish native latency or energy.

- [`ma2026approxtorch2`](../papers/2026-ma-approxtorch2.md): CUDA simulation speed does not establish hardware efficiency.

- Reviewed2026-12-09: [Hawkeye](../papers/2026-badash-hawkeye.md) reconstructs
  Tensor Core arithmetic for exact CPU replay. Its deferred whole-model and
  integer-GPU extensions are useful leads; existing Arbitor and MMA-Sim remain
  mandatory comparisons. Instruction agreement, complete execution fidelity,
  simulator runtime and validity of optimization rankings are distinct questions.

- [`oh2026qflash`](../papers/2026-oh-qflash.md): Live scales and fused integer accumulation; granularity costs.

- [FPGA QFlash](../papers/2026-lou-qflash-fpga.md): prepared quantization and live softmax state in fused HLS engines; distinct from the GPU QFlash current-scale implementation.

- [MixQuant](../papers/2026-misra-mixquant.md): randomized upstream quantized contexts for offline sensitivity scoring; budget-adaptive allocation is distinct from calibration-free live activation control.

- [RoMeo](../papers/2026-zhang-romeo.md): rotations plus dynamic exceptional-token handling; abstract/artifact evidence, full method and hardware transfer costs pending.

- [Activation sensitivity framework](../papers/2026-xu-activation-sensitivity.md): gradient-weighted PTQ covariance and propagation analysis; abstract-level evidence, not a verified live hardware estimator.

- [QuantDemoire](../papers/2025-chen-quantdemoire.md): Sampling-based activation ranges and frequency-aware image restoration calibration; revised2026 abstract checked.

- [ORQ-ViT](../papers/2025-he-orq-vit.md): ViT outlier decomposition and dequantization overhead; publisher excerpts/DOI metadata, full text pending.

- [DVD-Quant](../papers/2026-li-dvd-quant.md): Primary activation-scaling and bit-switching rules reviewed; implementation and hardware cost remain unverified.

- [HGA-Quant](../papers/2026-liu-hga-quant.md): Primary CAPS stage-plan construction and runtime switching reviewed; current-value-dependent planning is distinct.

- [Activation-density quantization](../papers/2021-vasquez-activation-density.md): Training-time density-guided precision/pruning and discrete PIM cost comparison; distinct from per-row inference decisions.

- [`urbinati2024sumtogether`](../papers/2024-urbinati-sum-together-design.md): Prepared precision and affine-correction hardware.

- [`hu2025signmagnitude`](../papers/2025-hu-sign-magnitude-dual-trees.md): SM/BLCS hardware; live selector unresolved.

- [`jiang2026collaborativekws`](../papers/2026-jiang-collaborative-kws-compression.md): Calibrated joint compression; FP16 deployment boundary.

- [Mannocci et al.](../papers/2026-mannocci-aimc-precision.md): AIMC review coefficients do not characterize another digital or photonic backend.

- [ALOHA-FP2I](../papers/2024-rathor-aloha-fp2i.md): Hardware rounding comparator; indexed excerpts only, without target-cycle or divider equivalence.

- [BSDiT](../papers/2026-wang-bsdit.md): Diffusion-specific rotation/quantization hardware comparator; screened abstract only, exact runtime policy unresolved.

- [AQuant CODEC](../papers/2026-song-aquant-codec.md): Exponent-similarity and delta-quantization hardware; screened abstract, full reconstruction/scheduling costs pending.

- [Kameleo](../papers/2026-geens-kameleo.md): Online workload-prefix precision selection; compare current-block adaptation, candidate-state costs and empirical quality guarantees.

- [Deltoris](../papers/2026-liu-deltoris.md): Temporal bit-sparse execution with cached-state and verification traffic; operator semantics and memory costs remain explicit.

- [MHDiff](../papers/2025-qi-mhdiff.md): Spatial precision/packing and reconstruction traffic comparator; official description only, full method pending.

- [MoBiQuant](../papers/2026-wang-mobiquant.md): Learned runtime weight-slice routing; distinguish activation control, preparation and conditional residue guarantees.

- [Guo2026](../papers/2026-guo-inherited-quantization-compensation.md): conditional compensation guarantees; local improvement is not a network guarantee.

Reviewed **2026-12-08**. [RAM](../papers/2026-kennedy-ram.md): isolated probe accuracy does not establish propagated-control reliability.

Reviewed **2026-12-08**. [Function-space sensitivity](../papers/2026-dhiman-function-space-sensitivity.md): calibrated weight-only results do not establish device costs.

- [DropSW](../papers/2026-andersen-dropsw.md): separate multiplication savings, traffic and complete-model quality.

- Refreshed 2026-12-08: [Beyond linear polynomials](../papers/2019-barabasz-nonlinear-polynomial-winograd.md) broadens the Winograd transform/accuracy comparator; simulated BF16 recognition and product counts do not establish fixed-array traffic or energy.

- [QUINN](../papers/2026-petrolo-quinn.md): DMA-managed near-memory dataflows, partial-output spills and measured traffic; operator/cold-cache limits remain explicit.

- Exact-fast-product comparator: [xie2026prefixfmm](../papers/2026-xie-prefix-invariant-fmm.md) — Bounded integer intermediates, calls confined to scale groups and prescribed rescaling order certify a reference operator; algebraic rank and fixed-array issue count remain distinct.

Additional switching comparator: [Layer-wise Weight Selection for Power-Efficient Neural Network Acceleration](../papers/2025-fang-layerwise-weight-energy.md) — Layer-specific activation/partial-sum switching model and prepared weight restrictions; simulated layer scope.

Additional switching comparator: [A Theoretical Framework for Stochastic Activity Prediction in Tensor Accelerator Wallace-Tree Multipliers](../papers/2026-metku-stochastic-activity-prediction.md) — Theoretical activity prediction plus a separate isolation guard; empirical and signal-level safety limits.

Additional activity/approximation comparator: [Adaptive Energy—Accuracy Trade-Offs in Configurable MAC Architectures for AI Acceleration](../papers/2026-alnuayri-configurable-mac-energy.md) — Fixed-interface approximate MAC modes selected from energy availability; separate arithmetic safety and clock feasibility.

Additional activity/approximation comparator: [On the impact of smart sensor approximations on the accuracy of machine learning tasks](../papers/2020-jahier-pagliari-sensor-approximation.md) — Approximate differential encoding and rounding for lower sensor-link activity; separate transmission from internal activation compute.

- Gating baseline clarification: [langhammer2024gateswitching](../papers/2024-langhammer-sparse-gate-switching.md) discloses held multiplier inputs during zero bypass and delayed pipeline control; count retained operands and accumulation separately.

- Reviewed2026-12-09: [Multifidelity importance sampling](../papers/2016-peherstorfer-multifidelity-importance.md)
  uses cheap surrogate information to guide expensive reference evaluations.
  Abstract/metadata coverage establishes the comparator; full sampling/support
  assumptions remain to be inspected before adopting its estimator. Statistical
  agreement is a different contract from per-execution arithmetic fidelity.

- Reviewed2026-12-09: [Optimal multi-fidelity best-arm identification](../papers/2024-poiani-optimal-multifidelity-identification.md)
  already formalizes joint alternative/fidelity allocation with confidence and
  cost guarantees. Its known bias envelopes and observation assumptions must
  be checked before transfer to adaptive numerical simulation or optimization
  rankings. A new application alone does not establish a new allocation method.
Additional comparator: [TorchLean rounding contracts](../papers/2026-torchlean-attention-rounding.md) — Arithmetic bridges, static observer guards and native correspondence are distinct obligations; focused source reading is not a compiled proof audit.
Additional comparator: [Information Limits and Output Geometry](../papers/2026-anonymous-attention-output-geometry.md) — Secondary-only theoretical comparator; distinguish reported quality/gate decisions, outward summary construction and unmeasured serving costs.
- [Gaussian Freivalds](../papers/2017-ji-gaussian-freivalds.md), primary Sections
  3–4.3: random residual checks are established; algebraic `AB` differs from a
  specified finite-arithmetic reduction, and fixed-input guarantees need a
  dependence argument before adaptive correction or estimator reuse.
- [Murray v7](../papers/2026-murray-floating-point-robustness.md): separate
  real/finite-reference deviation and the certifier's arithmetic; classifier
  robustness is a different observation contract from internal code/scale
  agreement or complete simulator-state equivalence.

- [FPRev](../papers/2025-xie-fprev.md): reconstructs fixed accumulation trees
  through masking probes; Section 3.2 explicitly excludes value-dependent and
  randomized accumulation orders. Compare this declared scope before extending
  arithmetic reconstruction to adaptive controllers.

- [Taming Bitwise](../papers/2026-yang-taming-bitwise.md): library dispatch
  profiles, reconstructed GEMM descriptors and assembly-level equivalence
  partitioning already support arithmetic-aware tuning. Treat machine-code
  correspondence, observed corpus agreement and system composition separately.

- [TAO](../papers/2026-yao-tao.md), reviewed v4: theoretical operator bounds,
  calibrated percentile profiles and graph dispute localization already support
  tolerance-aware verification. Section 3.1 excludes inter-operator propagation
  and ignores bound-arithmetic error; distinguish that model from a certificate
  preserving a specified custom arithmetic and all adaptive-controller state.

- [Matrix metamorphic-relation prediction](../papers/2018-rahman-matrix-metamorphic-relations.md):
  establishes automatic relation-label prediction; inspect its actual predicates
  before inferring coverage of numerical equivalence or adaptive-controller
  preservation. Table 1's permutative predicate checks output size.

- [SMT tensor-core semantics](../papers/2025-valpey-smt-tensor-cores.md),
  [generalized numerical feature tests](../papers/2025-khattak-gnft.md) and
  [historical numerical probes](../papers/2021-fasi-tensor-core-numerics.md)
  distinguish executable model discrimination from structural identification.
- [Accurate Models, explicit v4 refresh](../papers/2025-khattak-tensor-core-models.md)
  records the specific early-normalization/final-addend question in §4.1.2,
  footnote 3; broad arithmetic-model coverage does not answer every such case.
- [Ten-Four](../papers/2026-rout-ten-four.md): distinguish finite agreement from universal equivalence.
- [MixPert](../papers/2024-lin-mixpert.md): adaptive integer-core emulation is existing work.
- [Bit-exact inference verification](../papers/2026-cankaya-bit-exact-inference.md): kernel ordering and live state matter.

- [PaYN accelerator](../papers/2026-jin-payn-accelerator.md): Calibrated live dispatch, Sobol pairing and paid array/repacking organization.

- [Normalized Stability](../papers/2021-wu-normalized-stability.md): Error-budgeted stream convergence and profiled termination; distinguish per-input guarantees.

- [Streaming Accuracy](../papers/2022-hsiao-streaming-accuracy.md): Balanced prefix generation and the separate requirement of stream independence.

- [Stochastic versus deterministic cost](../papers/2015-manohar-stochastic-deterministic-cost.md): Matched accuracy/reliability comparison includes representation and communication.

- [Low-cost SNG sharing](../papers/2020-salehi-low-cost-sng.md): Prepared LFSR permutations minimize average correlation; not full independence or a tail certificate.

- [Pairwise-independent affine generators](../papers/2012-vadhan-pairwise-independence.md): Classical finite-field construction; variance and higher-order guarantees have different assumptions.

- [MixDiT](../papers/2025-kim-mixdit.md): Prepared mixed-MX allocation, channel reorder and precision-flexible systolic execution; simulator-based hardware comparison.

- [DiT-Serve report](../papers/2025-xin-dit-serve-report.md): Denoising-level continuous batching, remaining-work priority and heterogeneous GPU attention; Chapter 3 reading.

- [SGLang H3 AdaLN cache](../papers/2026-sglang-h3-adaln-plan-cache.md): Pinned schedule-plan preparation reuses a weight pass while preserving per-plan GEMM shape; bounded cache and invalidation are explicit.

- [Flash Multi-Head Feed-Forward Network](../papers/2025-zhang-flashmhf.md): Architecture-changing narrow-head FFN fusion; one tile constraint is not an impossibility result for all schedules.

- [Platensor](../papers/2026-luo-platensor.md): primary abstract on tile-level GPU precision exploration; exact refinement and runtime-control mechanisms remain unread.

- [`matos2024ceg4n`](../papers/2024-matos-ceg4n.md): Counterexamples refine prepared layer-weight bit assignments under a specified equivalence relation.

- [2024-foucart-radius-information](../papers/2024-foucart-radius-information.md): Optimal-recovery information limits under explicit linear/model-set assumptions; recovery guarantees do not include controller cost.

- [2026-pace-cascaded-approximation](../papers/2026-pace-cascaded-approximation.md): Indexed-primary precision cascade charges both passes and compares with exhaustive static controls; full methods and metadata pending.

- [Selecting Computations: Theory and Applications](../papers/2012-hay-selecting-computations.md): Paid computation selection and stopping; Bayesian utility differs from sure numerical safety.

- [Why Pay More When You Can Pay Less: A Joint Learning Framework for Active Feature Acquisition and Classification](../papers/2017-shim-active-feature-acquisition.md): Learned feature acquisition trades prediction loss against observation cost.

- [High-Rate Quantized Matrix Multiplication I](../papers/2026-ordentlich-high-rate-matmul.md): Generic quantized-MatMul rate/distortion; expected asymptotic bounds differ from live certificates.

- [sampson2017closed](../papers/2017-sampson-approximate-research.md): Methodological viewpoint: strong baselines, total control costs and domain quality; its broad title does not close narrower questions.
Residual diagnostic foundation, reviewed **2026-12-11**:
[Ogita–Rump–Oishi](../papers/2005-ogita-accurate-sum-dot-product.md), Algorithm 3.1/Theorem 3.4.


## Evaluation of jointly approximate computations

[Carson (2026)](../papers/2026-carson-balancing-inexactness.md),
`carson2026balancinginexactness`, is a numerical-analysis comparator for coupled
approximation and arithmetic error. Its experiments do not establish another
accelerator's energy. Compare joint and separate methods at the same declared
accuracy target, with preprocessing, conversion and observation costs included.

Additional comparator: [How to grade the accuracy of the BLAS](../papers/2026-demmel-grading-blas.md) — Preserve the reviewed numerical, observation and implementation scope.

Additional comparator: [Arithmetic-information disclosure](../papers/1997-daumas-sticky-accumulation.md) — Distinguish available numerical metadata from a validated policy and complete hardware cost.

Additional comparator: [nathan2013rebits](../papers/2013-nathan-recycled-error-bits.md) — Architecturally recycled addition errors already support correction; compare complete state and dataflow costs.

Additional comparator: [park2026odddot](../papers/2026-park-odddot.md) — Correct round-to-odd dot products can support narrower rounding; ordinary per-operation sticky sums do not suffice.

Additional comparator: [ferro2022stochasticprecision](../papers/2022-ferro-stochastic-neural-precision.md) — Stochastic precision tuning already uses diagnostic arithmetic and repeated realizations; separate it from observation-only sampling.

Additional comparator: [llvm2026scaledcontract](../papers/2026-llvm-scaled-contract.md) — Existing scale-map-aware contraction semantics; algebraic decomposition does not fix a bitwise arithmetic contract.

Additional comparator: [abdurakhmanov2026mxcholesky](../papers/2026-abdurakhmanov-error-controlled-mx-cholesky.md) — Error-controlled precision ladder includes underflow; the local representation theorem does not bound the final factorization error.

Quality-management comparator: [Rumba](../papers/2015-khudia-rumba.md) — prepared hardware predictors and selective recovery.

- [`clarke2003cegar`](../papers/2003-clarke-cegar.md): An established property-preserving abstraction and counterexample-driven refinement framework.

- [`giacobazzi2000complete`](../papers/2000-giacobazzi-complete-abstract-interpretations.md): Complete shells and cores already formalize systematic property-preserving domain changes; bit and service costs need explicit models.

- [`deshpande2014sbfe`](../papers/2014-deshpande-stochastic-function-evaluation.md): Compare fixed-order certificate stopping as well as fixed batches; known threshold/ranking methods provide stronger decision baselines.

- [`maron2019invariant`](../papers/2019-maron-invariant-equivariant-networks.md): Separate an observer symmetry restriction from certificate looseness; rounded reductions need their own invariance check.

- [`brunton2016koopman`](../papers/2016-brunton-koopman-invariant-subspaces.md): A low-dimensional observable state is not itself a low-cost finite-word observer or a hardware performance claim.

- [`mixon2023threeproofs`](../papers/2023-mixon-benedetto-fickus.md): Keep classical trace/rank/Frobenius arguments separate from finite-source verification and native observer cost claims.

- [`loukas2019reduction`](../papers/2019-loukas-graph-reduction.md): Compare identical reconstruction or scalar-query contracts; nonlinear moment acquisition and hardware service are separate from a projected-state approximation bound.

- [`wunderlich2003smarts`](../papers/2003-wunderlich-smarts.md): Sampled detailed simulation and warming are established; sampling confidence does not absorb an unknown model bias.

- [`wenisch2006simflex`](../papers/2006-wenisch-simflex.md): Matched-pair design comparisons already reduce sampling variance; arithmetic discrepancy and optional stopping require their own justified treatment.

- [`becker2001dwr`](../papers/2001-becker-rannacher-dwr.md): Compare goal-specific fidelity with established adjoint adaptivity; abstract access does not certify native cost or discontinuous-control bounds.

- [`rannacher2003adaptive`](../papers/2003-rannacher-adaptive-fem.md): Target-specific adaptivity is prior; price dual/reference acquisition and verify the actual execution graph assumptions.

- [`granzow2023linearization`](../papers/2023-granzow-linearization-errors.md): Adjoint verification and exact error representation differ from low-cost reference-free certification of controller decisions.

Additional comparator: [cicek2017relcost](../papers/2017-cicek-relational-cost.md) — Cost differences, relational cancellation and fallback to unary bounds already have a formal apparatus; numerical-model relations and useful certificate costs need separate justification.

Additional comparator: [chen2014floatselfcomposition](../papers/2014-chen-floating-self-composition.md) — Paired paths, robustness and interval-linear arithmetic abstraction are established; comparative architecture-ranking bias needs an explicit numerical and resource contract.

Additional comparator: [radicek2018monadic](../papers/2018-radicek-monadic-cost-refinements.md) — One-sided and cross-branch reasoning already extends relational cost expressiveness; useful finite-arithmetic certificates need additional justification.

Additional comparator: [zikelic2022differential](../papers/2022-zikelic-differential-potentials.md) — Potential/anti-potential summaries already avoid explicit execution alignment; termination, nondeterministic coupling and synthesis cost remain explicit premises.

Additional comparator: [bringmann2017cycleratio](../papers/2017-bringmann-cycle-ratio.md) — Classical parameterized-cycle and potential machinery is a baseline for comparison-bias graphs; zero denominators and concrete path feasibility require separate treatment.

Additional comparator: [volkov2022synchronization](../papers/2022-volkov-automata-synchronization.md) — Identical observations need not recover retained controller modes; reset words and state synchronization are established theory, with paid replay/reset obligations in applications.

Additional comparator: [lim2021rlibm32](../papers/2021-lim-rlibm32-rounding-intervals.md) — Output rounding cells and compositional interval constraints are established; live certificate acquisition, controller state and a finite GEMM reference need separate justification.

Additional comparator: [ringenburg2015quality](../papers/2015-ringenburg-quality-monitoring.md) — Explicit side-effect contracts and region rollback are prior; preserve native-state semantics, source histories and paid recovery in numerical-system comparisons.

Additional comparator: [pion2006lazyexact](../papers/2006-pion-fabri-lazy-exact.md) — Lazy interval/exact DAG evaluation and node-granularity optimization are prior; finite-reference GEMM interfaces and their acquisition/lifetime costs require explicit justification.

Additional comparator: [dijkstra1975guarded](../papers/1975-dijkstra-guarded-commands.md) — A final comparison predicate can induce earlier verification obligations; weakest preconditions alone do not provide an inexpensive numerical recovery procedure.

Additional comparator: [thushara2020backwardaccuracy](../papers/2020-thushara-forward-backward-accuracy.md) — Forward/backward accuracy analysis is prior; finite controller predicates, causal source recovery and the price of verification remain separate obligations.

Additional comparator: [rump2012errorestimation](../papers/2012-rump-error-estimation-sum-dot.md) — Underflow-aware native error bounds are prior. Source-only range admission and post-divergence comparison need a separate explicit construction; computing the reference first is not a cheap runtime guard.

Additional comparator: [rump2012fastinterval](../papers/2012-rump-fast-interval-matmul.md) — Row/column maximum bounds are an established alternative to an extra absolute-product GEMM. Grouped source summaries alone are not new; compare complete costs and finite-reference semantics.

Additional comparator: [almeida2016constanttime](../papers/2016-almeida-constant-time-verification.md) — A shared-observable relation is an existing verification abstraction. Native numerical coupling, paid acquisition and architecture-comparison costs still need explicit construction.

Additional comparator: [girard2007approximationmetrics](../papers/2007-girard-pappas-approximation-metrics.md) — Fidelity is relative to observed behavior in an established system-approximation framework. Comparing only present tensors omits mode/history scores when those are the actual scientific claim.

- [`ballard2011minimizing`](../papers/2011-ballard-minimizing-communication.md): Classical projection/segment bounds; distinguish resident tile capacity from complete communication.

- [`papp2025partialpebble`](../papers/2025-papp-partial-computations-pebble.md): Partial reductions already change the I/O model; edge partitions replace unsupported vertex-partition reasoning.

- [`dinh2023mappers`](../papers/2023-dinh-tensor-mappers-lower-bounds.md): Existing tensor communication/mapping program, with an explicit precision-dependent restriction on partial-sum storage.

- [`blelloch1993prefix`](../papers/1993-blelloch-prefix-sums.md): Associative scan and recurrence lifting are established; native rounding, summary closure and operator costs need explicit proofs.

- [`mikaitis2026stagnation`](../papers/2026-mikaitis-stagnation-detection.md): Existing dynamic absorption/stagnation diagnostics; distinguish one-trajectory counters from context-independent continuation summaries.

- [`benbasat2018approximatequery`](../papers/2018-ben-basat-approximate-query-processing.md): Existing approximate-rank state bounds; a native continuation reduction must preserve query and error conventions.

- [`farzan2019modular`](../papers/2019-farzan-modular-parallelization.md): Existing auxiliary-summary synthesis, complexity budgets and adversarial-context storage obstruction; native arithmetic still needs explicit domain construction.

- [`papadantonakis2009saturated`](../papers/2009-papadantonakis-saturated-accumulation.md): Existing compact saturated-accumulator transition and parallel composition; non-associativity alone is not a storage or sequential-work obstruction.

- [`denton2014affine`](../papers/2014-denton-affine-catalan.md): Compare a proposed general transition abstraction with existing periodic order-preserving maps before claiming a new scientific apparatus; this source establishes no hardware cost result.

- [`roughgarden2015streaming`](../papers/2015-roughgarden-streaming-communication.md): Existing prefix-state/future-query reductions; distinguish deterministic native witnesses from randomized communication bounds and logical state from physical service costs.

- [`grimm2020valueequivalence`](../papers/2020-grimm-value-equivalence.md): A general model-fidelity abstraction already preserves selected planning computations without reconstructing all dynamics; numerical validation needs a concrete new capability.

- [`grimm2021propervalue`](../papers/2021-grimm-proper-value-equivalence.md): Complete value equality is an established sufficient modeling contract; sampled local checks require separate reference-state and continuation guarantees.

- [`rudolf2018wasserstein`](../papers/2018-rudolf-wasserstein-perturbation.md): Existing quantitative perturbation bounds for approximate Markov models; marginal fidelity and a coupled whole-resource-trace bound have distinct proof obligations.

- [`alsmeyer2023nullhomology`](../papers/2023-alsmeyer-null-homology.md): Tightness of cumulative discrepancies is distinct from a uniform finite-resource bound; state equality is a sufficient modeling contract, not the only one.

- [`mit2015intervals`](../papers/2015-mit-interval-scheduling.md): Include a known optimal full-lookahead planner before treating a greedy grouping counterexample as a fundamental resource limitation.

- [`leboudec2001netcal`](../papers/2001-leboudec-network-calculus.md): Separate logical progress, complete-packet counters and timing guarantees under the actual FIFO and packetization premises.

- [`llnl2026zfperrorcontracts`](../papers/2026-llnl-zfp-error-contracts.md): Representation and transform error require distinct contracts.

- [`tyree2026safeguards`](../papers/2026-tyree-compression-safeguards.md): Existing composable safety checks; reference and acquisition costs remain explicit.

- [`agarwal2013mergeable`](../papers/2013-agarwal-mergeable-summaries.md): Summary mergeability needs a declared numerical query and acquisition contract.

- [`teuber2025finitecontrol`](../papers/2025-teuber-good-demons-bad-angels.md): Separate robust action availability, actual controller safety and implementation costs.

- [`diffenderfer2019zfperror`](../papers/2019-diffenderfer-zfp-error-analysis.md): Separate source conversion, transform and truncation errors before claiming fixed-accuracy codec guarantees; finite arithmetic and composition already have an explicit apparatus.

- [`qu2021arel`](../papers/2021-qu-arel-mutable-arrays.md): Mutable arrays and unequal executions already have a cost apparatus.

- [`albert2021abstractcost`](../papers/2021-albert-certified-abstract-cost.md): Cost certification does not supply a physical resource model.

- [`marandi2018equivalence`](../papers/2018-marandi-static-adjustable-equivalence.md): Static/adjustable equivalence has explicit uncertainty premises.

- [`morse2018wcec`](../papers/2018-morse-worst-case-energy-complexity.md): General data-dependent worst-case cost hardness is established.

- [`garey1976simplemaxcut`](../papers/1976-garey-simple-max-cut.md): Unweighted Max-Cut hardness is a prior premise, not a finite-test result.
- [`kolmogorov2004graphcuts`](../papers/2004-kolmogorov-graph-representability.md): Signed comparison scores need their own energy structure; pairwise regularity and label-switching methods are established baselines.

- [`barahona1982ising`](../papers/1982-barahona-ising-complexity.md): Dimension/field complexity boundaries are prior. Abstract/opening inspected only; full lattice reductions remain unaudited.

- [he2026appendobservational](../papers/2026-he-append-observational-attention.md): Future append observations and merge stability already have a state metric; continuous widths differ from native resource costs.

- [zhang2026certunda](../papers/2026-zhang-certunda.md): Focused Section4.2/5.4 revisit separates certificate looseness, quotient enclosure and the actual represented weights seen by an observer column.

- [`bartels2023filters`](../papers/2023-bartels-floating-filters.md): Compiled static/semi-static floating-point filters are an existing apparatus; a native tensor certificate still needs its source, receiver, metadata and fallback contracts.

- [`dong2022gdp`](../papers/2022-dong-gaussian-differential-privacy.md): Functional descriptors and tight adaptive composition already have an established apparatus.

- [`chen2010cpack`](../papers/2010-chen-cpack.md): Include lossless source controls, decompression and effective placement costs.

- [`riscv2026imescales`](../papers/2026-riscv-integrated-matrix-scale-semantics.md): Pin arithmetic disclosures before comparing simulator results.

- [`golovin2010ec2`](../papers/2010-golovin-equivalence-class-determination.md): Physical batching and hypothesis-family coverage remain application obligations.

- [`wan2026decisiondesign`](../papers/2026-wan-decision-focused-experimental-design.md): Match the actual decision and physical acquisition cost.

- [`giacobbe2020quantizedrobustness`](../papers/2020-giacobbe-quantized-network-robustness.md): Finite arithmetic semantics matter; distinguish fixed-point exact sums from rounded FP32 reductions.

- [`ranzato2004strong`](../papers/2004-ranzato-strong-preservation.md): Distinguish property preservation from physical service optimality.

- [`feizi2009multifunctional`](../papers/2009-feizi-multifunctional-compression.md): Asymptotic coding does not price physical information access.

- [`reissig2017feedback`](../papers/2017-reissig-feedback-refinement.md): Distinguish abstract feasibility from realizable control.

- [`calbert2026interfaces`](../papers/2026-calbert-control-interfaces.md): Controller-interface complexity is an established comparison axis.

- [`petreczky2013switchedrealization`](../papers/2013-petreczky-discrete-switched-realization.md): Output equivalence under known switching does not supply reference observations or a physical cost certificate.

- [`pnueli2002counterabstraction`](../papers/2002-pnueli-counter-abstraction.md): An abstraction valid for one property need not preserve exact resource scores; the inspected scope is the primary abstract only.

- [`banerjee2026precisionscheduling`](../papers/2026-banerjee-precision-switching-control.md): Separate synthesized controller schedules, numerical-model fidelity and target-array resource prices.

- [`wakaiki2015modemismatch`](../papers/2015-wakaiki-quantized-mode-mismatch.md): Sampled-mode mismatch bounds do not transfer to unrelated model trajectories without a valid information relation.

- [`rabin1959automata`](../papers/1959-rabin-scott-automata.md): Minimal states are not a host/runtime cost result; validate native source and rounding premises.

- [`saarikivi2017symbolicminimization`](../papers/2017-saarikivi-symbolic-transducer-minimization.md): Compare symbolic refinement and invariant-aware reduction before claiming a new numerical-state abstraction.

- [`reissig2011nonlinearabstractions`](../papers/2011-reissig-nonlinear-abstractions.md): Separate conservative history languages, exact native observers and priced resource claims.

- [`buchheim2025binaryextended`](../papers/2025-buchheim-binary-control-extended-formulations.md): Projecting switching behavior to resource bounds has existing optimization tools; preserve source and discretization contracts.

- [`bendotti2018minupdown`](../papers/2018-bendotti-min-up-down-polytope.md): Distinguish single-controller envelopes from coupled architectural feasibility.

- [`szabo2011validationcost`](../papers/2011-szabo-validation-cost.md): Validation abstraction, reference-comparison cost and component topology already interact; host validation times do not establish native arithmetic fidelity or hardware energy.

- [`grossman2020instancecertificates`](../papers/2020-grossman-instance-certificates.md): Do not benchmark discovery against a free certificate or equate bit queries with native memory service.

- [`fournarakis2021hindsight`](../papers/2021-fournarakis-in-hindsight.md): Whole-output spill/reread traffic belongs to a stated schedule; buffered and producer-fused controls need separate accounting.

- [`zheng2026trustworthyexecution`](../papers/2026-zheng-efficient-trustworthy-embodied.md): Charge assurance, contention and recovery under matched requirements; local speedups need not survive complete execution.

- [`flint2026eigenvalueenclosures`](../papers/2026-flint-eigenvalue-enclosures.md): Numerical spectral proposals require independent enclosures; documented practice is distinct from an audited implementation or a native cost result.
[Boolean-slice analysis](../papers/2016-filmus-boolean-slice.md): Preserve the residual support and probability law when interpreting matrix-based sensitivity or statistical quality estimates.
[Binary quadratic linearization](../papers/2021-hu-binary-quadratic-linearization.md): Equivalent costs and positivity certificates are established; a numerical constraint defect must not be silently treated as exact feasibility.

- [`shlezinger2019hardwaretask`](../papers/2019-shlezinger-hardware-task-quantization.md): Existing task-sensitive representation design; retain the statistical, dither and implementation-cost assumptions.

- [`demir2021bussgang`](../papers/2021-demir-bussgang-decomposition.md): Exact linear projection is established; diagonal gain and independent distortion require separate premises.

- [`bernardo2023nonuniformtask`](../papers/2023-bernardo-nonuniform-task-quantizers.md): Existing Bussgang-based design; verify nonlinear cross-moment closure before transferring decorrelation claims.

- [`polyanskiy2016testing`](../papers/2016-polyanskiy-wu-hypothesis-testing.md): Source-side and code-only monitors have different observation experiments; samples, query cost and device cycles remain separate.
