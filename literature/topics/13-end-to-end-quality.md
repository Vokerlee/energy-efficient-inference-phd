# 13 — End-to-end quality under runtime approximation

[Zitzler et al.](../papers/2003-zitzler-epsilon-indicator.md) define multiplicative coverage. [Helfrich et al.](../papers/2023-helfrich-scalarizations.md) compare scalarizations including the weighted maximum. For activation formats, derive the objective columns from the actual receiver and test whether the graph can produce the required gains.

[Zero-padding spectral bounds](../papers/2024-delattre-zero-padding-spectral-norm.md): Existing structured preparation; finite-matrix and filter-envelope sequences need separate convergence checks.

[Gram iteration](../papers/2023-delattre-gram-iteration.md): Established preparation-time spectral bounds; source-specific runtime observation is a separate task.

[Toeplitz convolution bounds](../papers/2021-araujo-toeplitz-lipschitz.md): A uniform convolution norm bound is a comparator for local receiving-error certificates; preserve padding and grid correction.

[batagelj2002generalizedcores](../papers/2002-batagelj-generalized-cores.md), [wood2015minimalcore](../papers/2015-wood-minimal-k-core.md), [li2019minimumcore](../papers/2019-li-minimum-k-core-search.md): Known largest-core peeling differs from minimum-group optimization; numerical realizability and fixed-versus-variable thresholds need explicit proofs.

[micciancio2013voronoi](../papers/2013-micciancio-voulgaris-voronoi.md): Closest-vector/coset geometry is prior; a fine reconstruction outside the coarse lattice is not an ordinary nearest-point membership query.

[barker1975diagonalcones](../papers/1975-barker-carlson-diagonal-cones.md): Original diagonal-cone dual inequalities and signed-star generators; finite-rounding realizability requires an additional numerical argument.

[ahmadi2019dsos](../papers/2019-ahmadi-dsos-diagonal-cones.md): Existing diagonal-cone generators and duality; distinguish a rounding-specific realizability theorem from inventing new conic machinery.

[boyd2004convexcones](../papers/2004-boyd-convex-dual-cones.md): Conic duality already expresses universal linear tests; an error-cone name alone adds no novelty.

[hubner2013levelset](../papers/2013-hubner-level-set-rounding.md): Existing geometric rounding framework; indexed primary excerpts only, without a complete theorem audit.

[Quantized verification complexity](../papers/2026-alsmann-quantised-verification-complexity.md): Universal verification and current-input admission have different quantifiers; fixed versus supplied arithmetic must be explicit. Focused problem-definition reading only.

[Precision Contract whitepaper](../papers/2026-sorenson-precision-contract-whitepaper.md): A proposed contract-relative encoding objective; distinguish elementary tolerance monotonicity from heuristic precision ordering.

[Ellipsoid Bounds for Convex Quadratic Integer Programming](../papers/2015-buchheim-ellipsoid-rounding.md): Existing rounding/optimization geometry; publisher-abstract scope only.

[When is rounding allowed in integer nonlinear optimization?](../papers/2014-hubner-rounding-property.md): Existing rounding/optimization geometry; publisher-abstract scope only.

[NestQuant lattice matrix products](../papers/2025-savkin-nestquant-lattices.md): Existing activation/weight quantization; QA-LDLQ uses explicit noise assumptions and calibrated preparation.

[Reverse Pinsker bounds](../papers/2019-binette-reverse-pinsker.md): Convex endpoint bounds already provide a general route to joint ratio/mass error corollaries; information acquisition is not free.

[Hilbert probability geometry](../papers/2023-cohen-fausti-hilbert-probability.md): Sharp normalized ratio-to-variation bounds are prior; support changes, signed receivers and native rounding require separate contracts.

[Zonotopic quantization analysis](../papers/2026-debbas-zonotopic-quantization.md) supplies a recent correlation-sensitive verification comparator.

[Sinking Point](../papers/2019-zorn-sinking-point.md) distinguishes dynamic
precision metadata from a sound error bound.

[Task-aware quantization](../papers/2026-levi-task-aware-quantization.md)
uses task-sensitive rankings and an explicit activation-noise proxy.

[Fan's maximum principle](../papers/1949-fan-eigenvalue-maximum.md) supports
a rank-budget comparison of sufficient local error bounds, not task quality.

[OneComp](../papers/2026-ichikawa-onecomp.md) integrates prepared propagation
correction and block reconstruction; distinguish current-input adaptation.

[Kantorovich inequality](../papers/1960-newman-kantorovich.md) supplies a necessary conditioning constraint; numerical inverses and finite certificates are distinct.

[Diagonal preconditioning](../papers/2025-ghadimi-diagonal-preconditioning.md) separates inexpensive Jacobi scaling from optimal worst-case conditioning; weighted-observer cost and neural contracts require separate checks.

[Berend–Kontorovich](../papers/2013-berend-kontorovich-kearns-saul.md) gives
a scalar MGF bound, not a whole-network risk guarantee; coordinate and shared
source laws must satisfy the vector concentration assumptions.

[PACS](../papers/2026-gu-precision-miscalibration.md), read at publisher-abstract
level only, reports quantization-dependent confidence distortion. A confidence
observer needs validation under its actual numerical policy.

[Learn then Test](../papers/2021-angelopoulos-learn-then-test.md) controls
population risk at declared calibration confidence, distinct from a pointwise
numerical guarantee or a guarantee for unseen mixtures of validated modes.

[Conformal Adaptation](../papers/2026-zaman-conformal-adaptation.md) bounds
expected missed signal mass, explicitly distinct from refined-output error.

[Janson](../papers/2004-janson-partly-dependent-sums.md) distinguishes
dependent sums from independent samples; a local noise law does not
automatically justify a full-output or network confidence claim.

[Switched systems](../papers/1999-liberzon-switched-systems.md) separates
fixed-mode stability from controller composition; neither implies task quality.

[PDE-based quantization](../papers/2022-ben-yair-pde-quantization.md) separates
local injection and propagation; monotone-activation assumptions matter.

[AFIQ](../papers/2026-anonymous-afiq.md) motivates quantization through small
activation derivatives; distinguish a heuristic from an interval error bound,
and its full-product quality path from its separately timed GEMM mix.

Additional comparator: [Conservative AMM v5](../papers/2026-uhlmann-conservative-amm-v5.md) — Protected query identities and residual risk do not automatically survive finite materialization or nonlinear consumers.

Additional comparator: [Generalized Wielandt inequality](../papers/2012-lin-sinnamon-wielandt.md) — Conditioning can control direction changes; rank and normalization domains constrain the claim.

Additional comparator: [Neural dimensional analysis](../papers/2026-kim-neural-dimensional-analysis.md) — Zero-floor directional stability differs from a finite runtime error contract.

Additional comparator: [Matched cross-time replay](../papers/2026-naouali-cross-time-directions.md) — Equal perturbation magnitude does not identify a transferable directional sensitivity.

Additional comparator: [PD-Quant](../papers/2023-liu-pd-quant.md) — Prediction-based objectives require calibration and overfitting controls.

Additional comparator: [Sign–magnitude geometry](../papers/2026-dong-sign-magnitude-geometry.md) — Ideal normalization geometry does not establish depth-wise quality guarantees.

Additional comparator: [Active anytime risk control](../papers/2024-xu-active-anytime-risk.md) — Sampled-risk guarantees, current-operation safety and changing-policy quality are distinct targets.

Additional comparator: [Matrix equilibration](../papers/1969-van-der-sluis-equilibration.md) — Norm/scaling improvements must be distinguished from useful error certification and final task quality.

Additional comparator: [Nonsubtractive dither](../papers/2000-wannamaker-nonsubtractive-dither.md) — Constant second moments do not imply independence or an unchanged nonlinear output law.

Additional comparator: [Randomized trace confidence](../papers/2011-avron-randomized-trace.md) — Estimated sensitivity needs confidence and fixed-operator assumptions before adaptive reuse.

Additional comparator: [Finite attention responses](../papers/2026-huang-finite-attention-responses.md) — Exact local readout changes differ from downstream gradient predictions and network guarantees.

Additional comparator: [HAC](../papers/2026-ichikawa-headwise-attention-correction.md) — Calibrated/learned attention correction differs from pointwise safety.

Additional comparator: [Complementary Lattice Correction](../papers/2026-nguyen-complementary-lattice-correction.md) — Calibration mean-shift improvement differs from conditional population MSE and from pointwise/network guarantees.

Additional comparator: [Sum-product error graphs](../papers/2025-castro-sum-product-rounding.md) — Recursive probabilistic arithmetic analysis and drift decomposition are established; nonlinear reuse requires its own bound.

Additional comparator: [Probabilistic neural rounding analysis](../papers/2026-beuzeville-neural-rounding.md) — Deterministic and probabilistic nonlinear-network bounds are established; implementation-specific activation assumptions and version scope matter.

Additional comparator: [Optimal moment inequalities](../papers/2005-bertsimas-optimal-moment-inequalities.md) — Distinguish moment-constrained probability guarantees from a particular finite rounding law and neural task quality.

Additional comparator: [Maximal couplings](../papers/2020-jacob-maximal-couplings.md) — Agreement probability concerns a declared joint law; it is not a neural-error or task-quality certificate.

Additional comparator: [Correlated Quantization](../papers/2022-suresh-correlated-quantization.md) — Unbiased scalar marginals and aggregate variance are different guarantees.

Additional comparator: [CoSR](../papers/2026-cai-cosr.md) — Local fixed-operand covariance optima do not establish nonlinear inference quality.

Additional comparator: [Quamba](../papers/2024-chiang-quamba.md) — Fixed-coefficient recurrence bounds do not automatically include control, readout or normalization errors.

Additional comparator: [Mamba-2 / SSD](../papers/2024-dao-mamba2-ssd.md) — Selective coefficients, skip content and gated RMSNorm all belong to the error path.

Additional comparator: [zhang2023qebverif](../papers/2023-zhang-qebverif.md) — Fully quantized differential reachability plus MILP; quantizer modeling differs from arbitrary device arithmetic.

Additional comparator: [paulsen2020neurodiff](../papers/2020-paulsen-neurodiff.md) — Paired ReLU convex bounds and selective symbolic state; finite hardware semantics need separate justification.

Additional comparator: [paulsen2020reludiff](../papers/2020-paulsen-reludiff.md) — Direct difference propagation with outward rounding; compare the actual reference and observation contract.

Additional comparator: [jiang2026scalestatefeedback](../papers/2026-jiang-scale-state-feedback.md) — State/scale feedback, exposure controls and functional loss; persistent scales use calibration.

Additional comparator: [li2026preservingupdates](../papers/2026-li-preserving-recurrent-updates.md) — Low-rank update bypass and directional rounding; refitting can shift old state values.

Additional comparator: [pollock2016exactstrong](../papers/2016-pollock-exact-strong-diffusion.md) — Retrospective random decisions from refining bounds; finite expected work needs more than convergence.

Additional comparator: [debortoli2025speculativediffusion](../papers/2025-de-bortoli-speculative-diffusion.md) — Exact-law Gaussian reflection with batched target verification; latency accounting differs from compute-bound energy.

Additional comparator: [zhou2026stepbystep](../papers/2026-zhou-step-by-step-bitwidth-search.md) — Timestep/layer bitwidth search; live-information contract remains unreviewed.

Additional comparator: [nistdlmfinterpolation](../papers/nist-dlmf-lagrange-interpolation.md) — Classical interpolation weights and conditional derivative remainder.

Additional comparator: [andena2026mixedrk](../papers/2026-andena-mixed-precision-runge-kutta-review.md) — Abstract-level survey of precision, roundoff and integration order.

Additional comparator: [alsayed2026adaptiverk](../papers/2026-al-sayed-adaptive-runge-kutta.md) — Embedded adaptive RK with prescribed mixed-precision stage patterns.

Additional comparator: [bhatia2000variance](../papers/2000-bhatia-davis-variance.md) — Known range/mean variance bound; distinguish retained moments, population weights and conservative finite arithmetic.

Additional comparator: [huang2026comixkv](../papers/2026-huang-comixkv.md) — Online range-based sensitivity and byte-budgeted cache widths; observed-window bound is distinct from future-block planning.

Additional comparator: [yu2026mxattention](../papers/2026-yu-mxattention.md) — Data-free analytical scale optimum and quantized-mass consistency for video attention; the defined objective differs from every tensor's empirical optimum.

Additional comparator: [wei2026compressionrisk](../papers/2026-wei-runtime-compression-risk.md) — Anytime cumulative-loss admission for KV writes; local served-TV laws and unresolved network propagation have distinct scopes.

Additional comparator: [wei2026witprobe](../papers/2026-wei-witprobe-attention-memory.md) — Typed update/select/read contracts and explicit metric bridges; distinguish available witnesses, certification strength and deployed evidence.

Additional comparator: [song2026zenattention](../papers/2026-song-zenattention.md) — Write-once FP4 records, live bias statistics and age-based eight-bit tiers for compute-heavy streaming video attention.

Additional comparator: [li2026vcattention](../papers/2026-li-vc-attention.md) — Online value grouping, block-mean restoration and quantized-mass normalization; permutation legality and preprocessing remain costs.

Additional comparator: [higham2002accuracy](../papers/2002-higham-numerical-accuracy.md) — Rounding-model and arithmetic-contract foundation; reading covers publisher excerpts and the author lecture, not the full book.

Additional comparator: [keung2026errorfeedback](../papers/2026-keung-error-feedback-design.md) — Metric-aware causal feedback and joint rotation; fixed-statistics optimum differs from finite-grid runtime guarantees.

Additional comparator: [anonymous2026retainedstate](../papers/2026-anonymous-retained-state-kv-certificates.md) — Secondary-only lead on retained receipts and adaptive value pages; primary guarantees remain unverified.

Additional comparator: [benbasat2026turboquanteden](../papers/2026-ben-basat-turboquant-eden-comparison.md) — Scale and residual-estimator comparisons supply stronger controls; reported accuracy does not establish hardware dominance.

Additional comparator: [zandieh2025turboquant](../papers/2025-zandieh-turboquant.md) — Explicit QJL residual correction; unbiased inner products differ from MSE and paid fixed-array execution.

Additional comparator: [vargaftik2022eden](../papers/2022-vargaftik-eden.md) — Established live rescaling and rotated quantization; sender independence and exact-scale assumptions limit transfer.

Additional comparator: [zandieh2024qjl](../papers/2024-zandieh-qjl.md) — Asymmetric Gaussian sign sketches; distinguish iid theory, practical orthogonalization and finite hardware formats.

Additional comparator: [cohen2015multiobjective](../papers/2015-cohen-multiobjective-sampling.md) — Known coordinated max-envelope sampling and ForEach/ForAll distinctions; sample size is not physical tile cost.

Additional comparator: [li2026certifiedsparse](../papers/2026-li-certified-sparse-attention.md) — Certified nested sampling already shares GQA scans; retained originals, scan floor and physical packing remain costs.

Additional comparator: [parger2022deltacnn](../papers/2022-parger-deltacnn.md) — Sparse incremental inference already addresses state, masks and floating-point drift with periodic resets.

Additional comparator: [gao2025modiff](../papers/2025-gao-modulated-diffusion.md) — Compensated temporal quantization with two retained states; finite arithmetic and cache costs remain explicit.

Additional comparator: [zeng2026samplingaware](../papers/2026-zeng-sampling-aware-quantization.md) — Prepared mixed-order trajectory alignment; solver-aware quantization is established, not autonomous hardware control.

Additional comparator: [shi2026quake](../papers/2026-shi-quake.md) — History-based filtering with calibrated statistics; distinguish model-conditional estimation from execution guarantees.

Additional comparator: [Stochastic Rounding in Low-Precision Transformer Inference: A Variable-Precision Emulation Study of a Small GPT-2](../papers/2026-chatelain-rounding-inference.md) — Site-dependent rounding in CPU arithmetic emulation; operand quantization, reduction order and final quality require separate controls.

Additional comparator: [Absorbing Quantization Error by Deformable Noise Scheduler for Diffusion Models](../papers/2026-yang-deformable-noise-scheduler.md) — Calibrated noise correction and timestep remapping; distribution preservation is different from trajectory identity.

Additional comparator: [Sound Mixed Fixed-Point Quantization of Neural Networks](../papers/2023-lohar-sound-fixed-point.md) — Offline MILP and interval ranges produce error-bounded fixed-point networks; target arithmetic is part of the proof.

Additional comparator: [Stochastic rounding: implementation, error analysis and applications](../papers/2022-croci-stochastic-rounding.md) — Established stochastic rounding theory and implementations; finite random-bit precision and dependence remain explicit.

Additional comparator: [Quantization Error as a Metric for Dynamic Precision Scaling in Neural Net Training](../papers/2018-taras-quantization-error-dps.md) — Stochastic fixed-point training with live overflow/error feedback; not a current inference contribution bound.

Additional comparator: [A tail inequality for quadratic forms of subgaussian random vectors](../papers/2012-hsu-quadratic-tail.md) — Known subgaussian quadratic-form tail bounds; explicit probability assumptions for randomized numerical controls.

Additional comparator: [TMPDiff](../papers/2026-lewandowski-tmpdiff.md) — Offline calibrated temporal precision schedules, additive-error approximation and adaptive bisection search.

Additional comparator: [6Bit-Diffusion](../papers/2026-su-sixbit-diffusion.md) — Calibrated previous-block-change predictor, live NVFP4/INT8 routing, outlier refresh and residual caching.

Reviewed: **2026-11-09**. Five new full-text focused notes and shared
quantization/low-rank evidence. Web discovery began 2026-11-08.

## Main conclusion

A runtime intervention is valid only after the altered computation is evaluated
through the complete model and its task. Local tensor error remains diagnostic;
it is not the acceptance criterion.

[Q-Diffusion](../papers/2023-li-q-diffusion.md),
[PTQD](../papers/2023-he-ptqd.md), and
[Q-Drift](../papers/2026-ryu-q-drift.md) show several existing approaches to
trajectory-level numerical behavior. They also introduce different calibration
and correction mechanisms that must be separated in comparisons.

## What must actually change

Quantized/pruned/projected activations must feed the next computation.
In iterative generation, later states must arise from the modified trajectory.

Three experiments answer different questions:

1. observing original activations and estimating local errors offline;
2. executing the whole model with quantize/dequantize interventions;
3. executing the whole model with physical-block arithmetic and scale/rounding
   semantics emulated.

The first is exploratory statistics. The second tests operand approximation.
The third additionally tests the numerical contract intended for hardware.
An ordinary floating-point GEMM after fake quantization does not automatically
reproduce reduced accumulation, block rescaling, or a changed reduction order.

## Quality depends on the task

| Task | Primary comparison examples | Diagnostic complements |
|---|---|---|
| Classification/detection | Established dataset task metrics | Logit and activation error |
| Language/speech | Task accuracy, perplexity, word error as applicable | Layer/output distribution changes |
| Image generation | Distributional quality and prompt alignment | Paired perceptual/pixel differences |
| Video generation | Temporal, motion, and content dimensions | Per-frame and trajectory differences |

[FID](../papers/2017-heusel-frechet-inception-distance.md) compares feature
distributions; [VBench](../papers/2024-huang-vbench.md) illustrates why video
needs multiple dimensions. Neither provides a universal acceptance threshold.

Use established model/task evaluations rather than one metric imposed across
all domains. Vision and generation remain examples, not the engine's scope.

## Controlled comparisons

Pin the checkpoint, input preprocessing, dataset split, sampler/schedule,
guidance, seed policy, generation length/resolution, and evaluation code.

Separate calibration/development inputs from final held-out evaluation.
Tune policy thresholds on development data, then freeze them for comparison.
Specify meaningful quality tolerances before inspecting the final results.

For stochastic generation, paired seeds help interpret changes, but identical
pixels are not the task objective. Conversely, a few attractive examples cannot
establish preserved output distribution or temporal quality. Report sampling
variation and metric uncertainty.

## Error structure and adaptation

Track clipping, bias, exceptional values, fallback, and errors across layers and
iterations. The same local MSE can have different downstream effects depending
on where and how the error occurs.

Condition diagnostics on the actual adapted trajectory. Replaying a policy
only on reference activations can miss the activation changes caused by earlier
decisions.

Per-step correction and precision adaptation should be separate ablations.
A sampler change, low-rank branch, or weight modification must not be silently
credited to the activation detector.

[ViDiT-Q](../papers/2025-zhao-vidit-q.md) and
[SVDQuant](../papers/2025-li-svdquant.md) are relevant full-model comparisons,
with their respective interventions preserved.

## What runtime hardware can know

Reference outputs, final labels, and future denoising states belong to offline
evaluation. A hardware policy may use only its defined observations and state.

A local clipping guard can constrain one failure mode; it cannot by itself
guarantee task quality. Any stronger guarantee needs explicit assumptions and
evidence. Present empirical acceptance separately from formal guarantees.

## Proposed acceptance procedure

First validate the reference model and evaluator. Then introduce one numerical
mechanism and verify that its runtime path is actually exercised.
Evaluate full-model quality before spending effort on detailed simulator work.

Only candidates meeting the task-quality requirement proceed to a credible
hardware cost comparison. Report Pareto trade-offs when tolerances differ;
do not rank policies using energy savings obtained at incomparable quality.

## Mathematical sources for error diagnostics

Supplement reviewed **2026-11-15**. [The Matrix Cookbook](../papers/2012-petersen-matrix-cookbook.md)
supports the moment algebra; [JCGM 100](../papers/2008-jcgm-uncertainty-propagation.md)
provides a first-order propagation reference with correlations;
[Higham and Mary](../papers/2019-higham-mary-probabilistic-rounding.md) provide
an explicit probabilistic rounding model. These sources support analytical
diagnostics, not an unqualified inference-quality guarantee. Separate cited
identities from chosen noise assumptions and validate the actual task.

## Projected error estimates

Supplement reviewed **2026-11-15**. [Hutch++](../papers/2021-meyer-hutchplusplus.md)
reviews standard stochastic trace identities; [Hutch#](../papers/2026-chen-hutchsharp.md)
provides a recent two-sided Frobenius-norm estimator. Such estimates concern a
declared fixed matrix, not final task quality. [Adaptive-input limitations](../papers/2012-hardt-adaptive-sketches.md)
mean that a selector's own observed score needs independent assessment when
its choices change the error being estimated.

## Search and limits

Primary web discovery on **2026-11-08**, with focused reading completed
**2026-11-09**, covered Q-Diffusion, PTQD, Q-Drift, FID, and VBench.
The selected versions are recorded in their canonical notes.

This is a targeted review. It does not establish a universal error budget,
guaranteed detector validity, or a complete evaluation suite.
No neural-network outputs were generated or measured during this review.

## Production dynamic-scaling example

Supplement reviewed **2026-11-22**. [Llama 3, Section 6.2](../papers/2024-dubey-llama-3.md)
reports dynamic row-wise FP8 scaling with additional restrictions. Its reported
rare corrupted responses, despite strong standard-benchmark results, motivate
checking generated-response distributions alongside aggregate task scores.
The reported settings are model-specific evidence, not a universal safe range.

## Local certificates and changed trajectories

Supplement reviewed **2026-11-22**. [Runtime-certified attention](../papers/2026-calver-runtime-certified-attention.md)
states bounds relative to a specified numerical reference. [WitCert](../papers/2026-wei-witcert.md)
separates an adaptive-safe deterministic tier from a probabilistic tier requiring
queries independent of stored dither. Neither reading establishes a general
whole-network task-quality certificate. Formal proof/artifact audits remain
pending; published claims are not reproduced results here.

[Activation Concentration](../papers/2026-yang-activation-concentration.md)
shows workload-dependent threshold/quality behavior. Recheck full inference
when pruning, reuse or quantization changes later activations and decisions;
a frozen-input or frozen-mask test alone misses that feedback.

## Approximation, compensation and preparation

Supplement reviewed **2026-11-22**. [RT-Lynx](../papers/2026-cong-rt-lynx.md)
separates native activation sparsity, norm compensation and trained correction.
[Prox](../papers/2026-liu-prox.md) uses a proxy for selection, then recomputes
retained values. [WiSparse](../papers/2026-chen-wisparse.md) calibrates its
weight-aware score. Preserve these distinctions in quality-matched comparisons.

[Product-aware rounding](../papers/2026-sao-product-aware-rounding.md)
coordinates errors in the receiving-product objective, but its accuracy bound
does not establish an efficient deployed selector. A local arithmetic bound
must remain distinct from empirical final-task quality.

## Local mask optimality and deployment

Supplement reviewed **2026-11-22**. [SparseSwaps](../papers/2025-zimmer-sparseswaps.md)
expresses a reconstruction loss with a Gram matrix. [VR-SparseQuant](../papers/2026-khaki-vr-sparsequant.md)
separates a local assignment guarantee from output/task quality. Exact local
mask minimization is not a whole-network guarantee or evidence of net energy
savings after its computation cost.

## What an acceptance guarantee refers to

Supplement reviewed **2026-11-23**. [CoMPAQt](../papers/2025-kabaha-compaqt.md)
uses prepared verification bounds and online precision refinement to preserve
classification relative to a specified reference model. It is not offline-only,
and its class-consistency property does not transfer automatically to diffusion
quality, arbitrary DAGs or device-specific floating-point rounding.

[Kernel Contracts](../papers/2026-veit-kernel-contracts.md) is a preprint
comparator for explicit reference semantics, tolerances and test protocols;
operator-contract composition is outside its completed results. A fast
arithmetic substitution can satisfy an empirical task tolerance while failing
a bit-accurate emulation contract. State which requirement is being tested.
Local error replay and whole-model execution remain complementary tests.

## Propagated error and spatial feedback comparators

Supplement reviewed **2026-11-23**. [Error Diffusion](../papers/2024-khodamoradi-error-diffusion.md)
explicitly distinguishes original from inherited quantized activations while
calibrating a DAG. [Dither NN](../papers/2019-ando-dither-nn.md) shapes spatial
error and trains corresponding networks. The first is not an online source
feedback controller; the second is not merely an offline rounding analysis.
Neither lower local MSE nor a zero-mean residual proves whole-model quality.
Use fixed-input local comparisons and cumulative model execution separately.

## Spatial noise distribution and downstream filtering

Supplement reviewed **2026-11-23**. [PREFILT](../papers/2025-makhov-prefilt.md)
connects quantization to frequency-domain filtering and reconstruction in
trained image-restoration systems. [Minami et al.](../papers/2020-minami-noise-shaping.md)
study diffusion-filter selection for weight quantization; full-text comparison
remains pending. A white-residual approximation can motivate a coefficient,
but actual deterministic residuals may be biased and correlated. Test both
same-input receiving errors and the complete modified model; reducing the
former does not establish improved final-task quality.

## Conditioning paths and input-dependent precision

Supplement reviewed **2026-11-23**. [TFMQ-DM](../papers/2024-huang-tfmq.md)
and its [journal extension](../papers/2025-huang-temporal-features.md) establish
that temporal conditioning can have disproportionate downstream influence.
They reconstruct/calibrate temporal modules; the extension also caches
optimized temporal features and chooses the maintenance strategy offline.
A small conditioning MAC share therefore does not establish low numerical
importance, and simply protecting these paths is not new.

[QLIP](../papers/2025-lee-qlip.md) already chooses layer/timestep precisions
from the current prompt using a trained controller and prepared quantizers.
Input-dependent selection must not be mislabeled as a static precision map.
Separate calibration/training, live decision inputs, block/graph granularity,
state and hardware scheduling when comparing a calibration-free controller.
Cache reuse additionally requires genuine sample independence and compatible
sampler/timestep conditions; it is not automatic for arbitrary networks.

## Image-decoder quantization and receiving-consumer scope

Supplement reviewed **2026-11-23**. [PassionSR](../papers/2025-zhu-passionsr.md)
quantizes both UNet and VAE using calibrated learned boundaries and channel
transformations. Low-bit decoding alone is not an unexplored application;
its offline parameter fitting must be distinguished from live source-group
conversion or hardware policy selection. Separately evaluate decoder-only
and complete-pipeline quality, with fixed conditions and component coverage.

[LatentQuant](../papers/2026-deng-latentquant.md) is currently abstract-only:
its VAE QAT example warns that good reconstruction can coexist with damaged
frozen downstream control. A final image decoder and a policy-facing encoder
have different consumer contracts; the full method remains a reading dependency.

Supplement reviewed **2026-11-23**: the English abstract of
[Tsubone et al.](../papers/2024-tsubone-training-data-noise-shaping.md) describes
training-data-dependent weight error redistribution. This adds a comparator
for adaptive noise-shaping claims; its full method remains a reading dependency.
Prepared weight correction and causal live activation feedback are distinct.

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

## Numerical decisions beyond a fixed path

Supplement reviewed **2026-11-24**: [FLUCTUAT](../papers/2013-goubault-fluctuat-unstable-tests.md)
models discontinuity error when finite-precision execution changes a branch;
[stable-test transformations](../papers/2018-titolo-eliminating-unstable-tests.md)
and [verified C generation](../papers/2020-titolo-test-stable-code.md) already
address detection and guarding. Fixed-path Jacobian reasoning must not silently
cover changed quantization/precision decisions. Stable decisions, tensor fidelity
and full-model quality are separate validation requirements.

## Attention component roles and proxy limits

Focused supplement **2026-11-24**. [Dewage et al.](../papers/2026-dewage-attention-component-sensitivity.md)
separate projection reconstruction error, component role and layer identity
under single-projection LLM weight quantization. This supports an explicit
component-level comparator, not universal V protection or a result for live
vision activation rounding. Compare actual final outputs/tasks, and retain
matched arithmetic topology when splitting a fused QKV operation.

## Transform and geometry comparators

Supplement reviewed **2026-11-24**. [Channel balancing](../papers/2022-chikin-winograd-balancing.md),
[quantization-friendly transforms](../papers/2024-protsenko-quantization-friendly-winograd.md)
and [Wino Vidi Vici](../papers/2024-mori-wino-vidi-vici.md) distinguish calibration,
model-independent preparation and training. [Concentration–alignment analysis](../papers/2026-federici-concentration-alignment.md)
provides a direct geometry comparator at abstract-reading scope. These broad
connections are established; a new live mechanism needs a specific difference
and matched numerical/cost evidence. Individual records state reading limits.

## Reconstruction and generation are separate tests

Supplement reviewed **2026-11-30**. [Rombach et al.](../papers/2022-rombach-latent-diffusion.md)
separate perceptual reconstruction and latent generative modeling. Paired
decoder output error diagnoses an intervention but does not establish preserved
generation quality. Match sampler, conditioning, compression and evaluation
sample counts before comparing a complete pipeline.

## Interaction-aware offline precision assignment

Supplement reviewed **2026-11-30**. [CLADO](../papers/2025-deng-clado.md)
uses individual/pairwise loss interventions and an integer quadratic program.
[CoopQ, previously IMPQ](../papers/2026-zhao-coopq.md), estimates interactions
from progressive-quantization permutations and solves a memory-constrained
allocation. Both already go beyond independent per-layer sensitivity scores.
Their weight-precision preparation differs from live activation decisions,
and neither supplies a universal error certificate or a target-chip energy
objective. Error propagation can inform a new cost/decision model, but its
use in offline bit assignment is not itself a novelty claim.

## Temporal correction and within-network propagation

Supplement reviewed **2026-11-30**. [TCEC](../papers/2025-liu-tcec.md)
fits timestep/channel corrections offline and applies them during denoising.
Its simplified temporal recurrence and low-rank quantization backend are
important comparison conditions. Temporal correction does not automatically
model the layerwise propagation inside a denoiser. Conversely, a layerwise
error model does not establish a novel diffusion correction scheme. Keep
these two axes and their costs explicit; a smaller norm upper bound is not
an input-by-input guarantee that actual errors decrease.
## Output-sensitive rounding and local guarantees

[YAQA](../papers/2026-tseng-yaqa.md) is a prepared weight-rounding comparator.
Keep its local Hessian-proxy guarantees separate from exact full-model
quality and live activation precision selection.


## Reference backend versus accuracy

Reviewed **2026-12-01**. The [Reactor decoder report](../papers/2026-reactor-wan-decoder.md) compares alternate accumulation paths against both the original and FP32. Larger disagreement with the original need not mean larger mathematical error.

## Teacher-suffix sensitivity in decoder compression

Reviewed **2026-12-01**. [LightVAE: Towards Compact and Efficient Video Autoencoders](../papers/2026-gu-lightvae.md): LightVAE already uses downstream gradients and signed discrepancies during recovery.

## Storage error inside predictive reuse

Reviewed **2026-12-01**. [LRQ-Cache: Compressing Feature Caches in Video Diffusion via Low-Rank Approximation and Quantization](../papers/2026-yao-lrq-cache.md): LRQ-Cache separately analyzes storage and predictor error amplification.

## Input error versus receiving error

Reviewed **2026-12-01**. [QuantWM: Temporally Consistent 2-Bit KV Cache Quantization for Video World Models](../papers/2026-zhao-quantwm.md): QuantWM reports different key-reconstruction and attention-output error rankings.

Reviewed **2026-12-01**. [Tuncer et al.](../papers/2026-tuncer-quantized-keys-bias.md)
derive a runtime attention-score bias correction from key quantization steps
and query squared norms. This is an existing receiving-operation-aware
alternative to minimizing tensor MSE. Uniform independent noise is an
assumption; grouped reductions and score updates need hardware accounting.
It does not directly correct ordinary convolution outputs.

Reviewed **2026-12-01**. [CacheQuant: Comprehensively Accelerated Diffusion Models](../papers/2025-liu-cachequant.md): Joint caching/quantization error optimization precedes a new controller. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-01**. [Q&C: When Quantization Meets Cache in Efficient Image Generation](../papers/2025-ding-quantization-meets-cache.md): Cache/quantization variance compensation already has calibrated baselines. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-01**. [QBasicVSR: Temporal Awareness Adaptation Quantization for Video Super-Resolution](../papers/2025-zhang-qbasicvsr.md): Temporal bit adaptation mixes runtime decisions and calibrated layer factors. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-01**. [Dynamic Network Quantization for Efficient Video Inference](../papers/2021-sun-dynamic-video-quantization.md): Frame-dependent precision selection has trained-policy baselines. Reading scope and limits are stated in the canonical review.

Reviewed **2026-12-02**. [elarar2025mixedaccumulation](../papers/2025-el-arar-mixed-accumulation.md): Low-precision first pass, output-based sensitivity estimates and selective higher-precision recomputation already exist.


## Calibrated scaling and live approximate-MAC modes — 2026-12-02

[AEMAC](../papers/2026-liu-aemac.md) combines online magnitude dispatch and fixed bias injection with offline-prepared scales/thresholds. Distinguish current-mode selection from autonomous range adaptation; the uniform-error mixture is conditional, not a general output-quality guarantee.


## A Bootstrap Method for Error Estimation in Randomized Matrix Multiplication — 2026-12-02

[Canonical review](../papers/2019-lopes-bootstrap-matrix-error.md). Input-specific statistical error/cost estimation; confidence and bootstrap costs require explicit assumptions. Keep original preparation, error source and cost scope explicit before transferring conclusions.

## Conditioning is not a task-quality guarantee

[NOVA](../papers/2025-lohia-nova.md), reviewed 2026-12-02, explicitly separates
conditioning from representability and quantization granularity. Its reported
classification gains need reproduction and do not settle generative quality
or the validity of a live switching policy.

## Fixed Point Quantization of Deep Convolutional Networks — 2026-12-02

[Canonical review](../papers/2016-lin-fixed-point-quantization.md). Prepared statistics and approximate noise propagation underpin analytical bit allocation; not a current-block hardware guarantee. Reading scope and preparation/runtime distinctions are recorded there.

## Understanding LLM Quantization through Activation-Guided Compensation and Orthogonal Residuals — 2026-12-02

[Canonical review](../papers/2026-narita-activation-guided-residuals.md). Exact compensation/residual split and second-moment scaling; backpropagation-free preparation still uses calibration. Reading scope and preparation/runtime distinctions are recorded there.

## SaturQ: Saturation-Aware Mixed-Precision Quantization — 2026-12-02

[Canonical review](../papers/2026-hill-saturq.md). Calibrated nonlinear damage prediction and allocation; activation interactions challenge additive error budgets. Reading scope and preparation/runtime distinctions are recorded there.

## Network–policy interaction

[Frank and Ardis](../papers/2025-frank-catastrophic-dynamic-ptq.md): trained per-example policies under a summed-width constraint; distinguish that budget from energy.

## Residual dynamics and precision placement

[DynamicPTQ](../papers/2026-zhao-dynamicptq.md): calibrated layer-width placement differs from per-token ranges and an online current-block width selector.


## Approximate normalization providers — 2026-12-03

[Kang and Wang (2026)](../papers/2026-kang-softmax-rmsnorm.md): see the canonical review.

- [`chang2025inputerrors`](../papers/2025-chang-input-quantization-errors.md): residual sensitivity and normalization; runtime transfer requires a separate contract.


## Matched pruning/quantization comparison — 2026-12-04

[Kuzmin et al.](../papers/2023-kuzmin-pruning-vs-quantization.md): see the canonical review for the error/compression comparison and limits of transferring weight results to live activation control.

[Quark Wan2.2](../papers/2026-yu-quark-wan22.md): see the canonical review for calibration, expert coverage and numerical-versus-native evaluation boundaries.

[GCQ-ViT](../papers/2025-peng-gcq-vit.md): see the canonical review for mean-error correction and its comparison limits.

[Data-Free Quantization Through Weight Equalization and Bias Correction](../papers/2019-nagel-data-free-quantization.md): see the canonical review for mean-error correction and its comparison limits.

[buratti2026trewa](../papers/2026-buratti-trewa.md): Live attention-entropy-guided wavelet token reduction; distinguish batch-dependent policy from local matrix-input coding. Access and transfer limits are in the canonical review.

[urban2026approximatehaar](../papers/2026-urban-approximate-haar.md): Approximate-add/subtract Haar hardware; public abstract/intro scope, no transferred quality or energy numbers. Access and transfer limits are in the canonical review.

[yang2019dasnet](../papers/2019-yang-dasnet.md): Energy-ranked live activation masks and quantized deployment are existing mechanisms; rate preparation, finetuning, matrix-axis and ranking costs remain explicit.

[OrbitQuant: Data-Agnostic Quantization for Image and Video Diffusion Transformers](../papers/2026-lee-orbitquant.md): Calibration-free normalized/rotated codebooks with live token norms; reported products dequantize to BF16, and dynamic AdaLN has a separate path. Reading scope and limits are in the canonical review (2026-12-04).

- Refreshed 2026-12-05: [Adaptive Precision Floating-Point Arithmetic and Fast Robust Geometric Predicates](../papers/1997-shewchuk-adaptive-predicates.md). Adaptive filtering/refinement prior; inspected scope and neural-hardware limitations recorded explicitly.

- Refreshed 2026-12-05: [Interval arithmetic yields efficient dynamic filters for computational geometry](../papers/2001-bronnimann-interval-filters.md). Adaptive filtering/refinement prior; inspected scope and neural-hardware limitations recorded explicitly.

[S2D: Selective Spectral Decay for Quantization-Friendly Conditioning of Neural Activations](../papers/2026-chavan-spectral-decay.md): Training-time selective spectral conditioning for activation outliers; compare model families and avoid transferring spectral correlations into live guarantees. Reading scope and limits are in the canonical review (2026-12-05).


- [Unified Hessian-guided PTQ](../papers/2026-toftrup-unified-hessian-ptq.md)
  separates current-input scales from calibrated clipping and sensitivity.

Additional comparator: [MosaicQuant / ZipperQuant](../papers/2026-hu-mosaicquant.md).


## Automatic assignment and its interaction boundary — 2026-12-06

[NVIDIA AutoQuantize](../papers/2026-nvidia-autoquantize.md) prepares assignments
using gradient-weighted output errors and an effective-weight-bit ILP budget.
It explicitly identifies joint quantization effects and hardware costs as open
extensions. Distinguish this calibrated search from cheap current-row control;
its score and bit budget are not universal accuracy or physical-energy bounds.

- [Boldo and Melquiond](../papers/2008-boldo-rounding-to-odd.md): established round-to-odd intermediates; verify the exact downstream rounding contract before reusing a compact carrier.

- [Diff4Diff](../papers/2026-bich-diff4diff.md): fixed, unfitted CFG mean/difference coordinates already exist; paired-source availability and hardware costs remain explicit.

- [GCBT](../papers/2026-jiang-gcbt.md): calibrated guidance-aware branch rotations are prior art; current-block adaptation and its cost need separate evidence.

- [GAMP](../papers/2026-shafi-gamp.md): offline guided-output activation allocation; distinguish gap-only, branch-wise and final guided metrics, and test actual fixed-width controls.

Additional comparator: [Stochastic precision](../papers/2026-jin-stochastic-adaptive-quantizer.md).

- Refreshed2026-12-06: [`sglang2026vaewinograd`](../papers/2026-sglang-video-vae-winograd.md): pinned video-VAE spatial F2/F4 source uses FP16 packing, cached filters and guarded causal reuse. Compare intermediate storage and quality fallback; no producer-grid INT or target-energy result is established.

- [`ma2026approxtorch2`](../papers/2026-ma-approxtorch2.md): Arithmetic-emulation comparator; distinguish retraining from unchanged-network acceptance.

- [MixQuant](../papers/2026-misra-mixquant.md): randomized upstream quantized contexts for offline sensitivity scoring; budget-adaptive allocation is distinct from calibration-free live activation control.

- [Activation sensitivity framework](../papers/2026-xu-activation-sensitivity.md): gradient-weighted PTQ covariance and propagation analysis; abstract-level evidence, not a verified live hardware estimator.

- [VisionMX](../papers/2026-cohen-visionmx.md): Primary AAC calibration objective reviewed; prepared channel correction is distinct from dynamic block scales.

- [QuantDemoire](../papers/2025-chen-quantdemoire.md): Sampling-based activation ranges and frequency-aware image restoration calibration; revised2026 abstract checked.

- [ORQ-ViT](../papers/2025-he-orq-vit.md): ViT outlier decomposition and dequantization overhead; publisher excerpts/DOI metadata, full text pending.

- [DVD-Quant](../papers/2026-li-dvd-quant.md): Primary activation-scaling and bit-switching rules reviewed; implementation and hardware cost remain unverified.

- [HGA-Quant](../papers/2026-liu-hga-quant.md): Primary CAPS stage-plan construction and runtime switching reviewed; current-value-dependent planning is distinct.

- [Mannocci et al.](../papers/2026-mannocci-aimc-precision.md): Exact digital reconstruction does not prove analog fidelity; retain slice-error correlations.

- [Kameleo](../papers/2026-geens-kameleo.md): Online workload-prefix precision selection; compare current-block adaptation, candidate-state costs and empirical quality guarantees.

- [MoBiQuant](../papers/2026-wang-mobiquant.md): Learned runtime weight-slice routing; distinguish activation control, preparation and conditional residue guarantees.

- [CentriQ](../papers/2026-jovanovic-centriq.md): live mean/range estimation with original-weight rank-1 restoration.

- [Guo2026](../papers/2026-guo-inherited-quantization-compensation.md): conditional compensation guarantees; local improvement is not a network guarantee.

- [AQuant](../papers/2023-li-aquant.md): calibrated rounding borders evaluated on current activations; fused preparation remains a strong comparator.

- [SSDi8](../papers/2026-kim-ssdi8.md): persistent integer dataflow with prepared mean correction; online statistics and physical costs remain separate.

Reviewed **2026-12-08**. [RAM](../papers/2026-kennedy-ram.md) distinguishes local-objective prediction from final allocation quality.

Reviewed **2026-12-08**. [Function-space sensitivity](../papers/2026-dhiman-function-space-sensitivity.md) tests directional interference and decision-level validity beyond ranking.

- [Fixed-point smoothing](../papers/2026-lam-fixed-point-smoothing.md): calibrated group interactions, distinct from live control.

- [DropSW](../papers/2026-andersen-dropsw.md): outlier pairing, reverse contamination and batch-invariance limits.

- Refreshed 2026-12-08: [Beyond linear polynomials](../papers/2019-barabasz-nonlinear-polynomial-winograd.md) broadens the Winograd transform/accuracy comparator; simulated BF16 recognition and product counts do not establish fixed-array traffic or energy.

- Complex-quantization comparator: [geng2026complexfield](../papers/2026-geng-complex-field-quantization.md) — Trained real/imaginary coupling and layer widths; indexed training/method sections, not autonomous current-group range selection.

- Exact-fast-product comparator: [xie2026prefixfmm](../papers/2026-xie-prefix-invariant-fmm.md) — Bounded integer intermediates, calls confined to scale groups and prescribed rescaling order certify a reference operator; algebraic rank and fixed-array issue count remain distinct.
Additional comparator: [EFQ-Softmax](../papers/2026-han-efq-softmax.md) — Offline attention-output calibration and downstream quality checks differ from per-execution error guarantees; vector-stage timing is a separate measurement.
Additional comparator: [TorchLean attention rounding](../papers/2026-torchlean-attention-rounding.md) — Conditional normalized-output contracts do not automatically cover signed feedback or arbitrary probability-code generation.
Additional comparator: [Information Limits and Output Geometry](../papers/2026-anonymous-attention-output-geometry.md) — Reported attainable joint moment envelopes and calibrated local tolerances; primary proof assumptions remain unread.
- [Floating-point-sound robustness](../papers/2026-murray-floating-point-robustness.md):
  primary v7 distinguishes real sensitivity, finite-execution deviation and
  certifier rounding. Its activation and arithmetic assumptions must accompany
  any transfer to adaptive inference or numerical simulation.

- [Normalized Stability](../papers/2021-wu-normalized-stability.md): Error-budgeted stream convergence and profiled termination; distinguish per-input guarantees.

- [Pairwise-independent affine generators](../papers/2012-vadhan-pairwise-independence.md): Classical finite-field construction; variance and higher-order guarantees have different assumptions.

- [Work In Progress: Linear Transformers for TinyML](../papers/2024-scherer-waveformer.md): Trained integer linear attention protects the denominator stabilizer; unchanged-checkpoint runtime adaptation is a different contract.

- [Norm x Direction: Restoring the Missing Query Norm in Vision Linear Attention](../papers/2026-meng-norm-direction.md): Mapped-query norm cancellation and a changed feature map; stabilizers and finite quantized rewrites require separate analysis.

- [2024-foucart-radius-information](../papers/2024-foucart-radius-information.md): Optimal-recovery information limits under explicit linear/model-set assumptions; recovery guarantees do not include controller cost.

- [2025-ben-khalifa-dominance-quantization](../papers/2025-ben-khalifa-dominance-quantization.md): Static class-preserving precision allocation is reported in the primary abstract; full theorem assumptions remain unread.

- [Stochastic Rounding Variance and Probabilistic Bounds: A New Approach](../papers/2023-el-arar-variance-sr.md): Variance-based SR bounds; operation-rounding and activation-rounding contracts differ.

- [Probabilistic error analysis of limited-precision stochastic rounding](../papers/2025-el-arar-limited-sr.md): Finite random bits introduce bias; probability guarantees retain implementation assumptions.

- [aguirre2024errorcredits](../papers/2024-aguirre-error-credits.md): Established probability-budget composition; separate it from numerical error transport and device-specific arithmetic contracts.

- [zhang2026certunda](../papers/2026-zhang-certunda.md): Direct adaptive-fidelity comparator: correctly rounded results differ from permitted-error pre-GEMM activation decisions.

## Lower-tail information for an upper error witness

[Zubkov (1998)](../papers/1998-zubkov-laplace-bounds.md), citation key
`zubkov1998laplacebounds`, establishes moment-based Laplace-transform bounds
for nonnegative variables. This is a classical comparison when turning small
observed projection energy into an upper error-norm bound. It differs from
using an upper-tail theorem to obtain a lower norm witness. A finite projection
law, conditional independence, arithmetic allowance and paid acquisition are
separate requirements; no hardware observer or final-task result is reproduced.

## Hardware randomized verification has established precedents

[Lisbôa–Erigson–Carro (2007)](../papers/2007-lisboa-matrix-checker.md),
`lisboa2007matrixchecker`, implements complementary binary Freivalds checks
in a combinational hardware example. Its single-result-error contract,
positive integer arithmetic and area/operation-count evaluation differ from
a relative dense approximation gate on a fixed tiled matrix array. Prepared
state, numerical allowances, data movement and early commitment still need
specific comparisons; the existence of hardware checking is not a new claim.
Error-free diagnostic foundation, reviewed **2026-12-11**:
[Ogita–Rump–Oishi](../papers/2005-ogita-accurate-sum-dot-product.md), Sections 2–3.


## Coupled sources of numerical inexactness

[Carson (2026)](../papers/2026-carson-balancing-inexactness.md),
`carson2026balancinginexactness`, illustrates why arithmetic precision should
be evaluated against the actual approximation objective. Neural propagation,
cross-error interactions and final-quality contracts still need their own
analysis; an isolated tensor threshold is not automatically that objective.

Additional comparator: [LAMP: Look-Ahead Mixed-Precision Inference of Large Language Models](../papers/2026-budzinskiy-lamp.md) — Preserve the reviewed numerical, observation and implementation scope.

Additional comparator: [SemanticDialect: Semantic-Aware Mixed-Format Quantization for Video Diffusion Transformers](../papers/2026-jang-semanticdialect.md) — Preserve the reviewed numerical, observation and implementation scope.

Additional comparator: [LampAttention](../papers/2026-budzinskiy-lampattention.md) — Block-aware adaptive refinement and dedicated hardware are already studied.

Additional comparator: [ferro2022stochasticprecision](../papers/2022-ferro-stochastic-neural-precision.md) — Stochastic precision tuning already uses diagnostic arithmetic and repeated realizations; separate it from observation-only sampling.

Additional comparator: [abdurakhmanov2026mxcholesky](../papers/2026-abdurakhmanov-error-controlled-mx-cholesky.md) — Error-controlled precision ladder includes underflow; the local representation theorem does not bound the final factorization error.

Representation-symmetry comparator: [GaugeQuant](../papers/2026-bento-gaugequant.md) learns rotations during training; full-precision invariance is distinct from quantized-family equivalence.

Quadratic-bound comparator: [CoS-VQ](../papers/2026-xu-cos-vq.md) uses residual-aware block majorization for prepared weight-code/scale optimization; a live observer needs a separate contract and cost analysis.

Quality-management comparator: [Rumba](../papers/2015-khudia-rumba.md) — prepared hardware predictors and selective recovery.

Representation comparator: [wang2020bitsplit](../papers/2020-wang-bit-split-ecaq.md) — prepared activation-scale folding and weight reconstruction.

Representation comparator: [li2026osaq](../papers/2026-li-osaq.md) — additive weight-range suppression under a second-order near-null model.

Representation comparator: [zhao2025q2n](../papers/2025-zhao-q2n.md) — approximate calibration-null projection and practical channel-scale fitting.

Representation comparator: [studer2014democratic](../papers/2014-studer-democratic-representations.md) — established range minimization within a linear-output equivalence class.

- [`wang2026arhq`](../papers/2026-wang-arhq.md): Compare prepared residual geometry with live observations and actual output quality; reading limits are in the canonical review.

- [`song2026kliquant`](../papers/2026-song-kli-quant.md): Compare prepared residual geometry with live observations and actual output quality; reading limits are in the canonical review.

- [SiftMax](../papers/2026-zeng-siftmax.md): Selective refinement with separately stored codes; see the reviewed bound and ranking scope.

- [Inner Product Aware Quantization](../papers/2026-white-inner-product-quantization.md): Directional-variance optimization; distinguish prepared codebooks, runtime activation decisions and realized-error contracts.

- [SPEAR](../papers/2026-liu-spear.md): Input-adaptive compensation, prepared placement and phase-aware execution; not a free pre-projection skip certificate.

- [RAMP](../papers/2026-wan-ramp.md): Contraction and a uniform injection allowance support depth-based placement, rather than a live block decision.

- [Compressing Looped Models](../papers/2026-kolawole-compressing-looped.md): Settling, precision refinement and their reviewed scope.

- [Q-DEQ](../papers/2026-yang-q-deq.md): Post-solve fake quantization and extra solver evaluations.

- [`birken2015inexactfixedpoint`](../papers/2015-birken-inexact-fixed-point.md): Inexact inner stopping, convergence assumptions and inspected-version boundary.

- [`dallanese2019inexactkm`](../papers/2019-dallanese-inexact-running-km.md): Inexact moving-map analysis; uniform domain bounds and averaged-versus-pointwise residual scope.

- [`winston2020mondeq`](../papers/2020-winston-monotone-equilibrium.md): Structured implicit layers and strong splitting-solver baselines; monotonicity differs from raw-map contraction.

- [`li2026mondeqquantization`](../papers/2026-li-mondeq-quantization.md): Both weight perturbations and per-iteration activation/arithmetic errors; adaptive precision is already discussed.

- [`bai2022hyperdeq`](../papers/2022-bai-neural-equilibrium-solvers.md): Trained content-dependent history control; reference generation and nonlinear residual evaluation remain paid.

- [`proximalsolvers2026cachedimages`](../papers/2026-proximalsolvers-cached-images.md): Cached affine extrapolation with finite-error acceptance is already implemented; neural/hardware transfer alone is not novelty.

- [`xue2022inexactanderson`](../papers/2022-xue-inexact-anderson.md): Residual-relative evaluation accuracy and history conditioning already govern inexact acceleration; one-step assumptions limit transfer.

- [`fickus2012nerf`](../papers/2012-fickus-erasure-robust-frames.md): Classical uniform subcollection conditioning; distinguish absolute spectral scales and copy/routing constraints.

- [`arai2025qep`](../papers/2025-arai-qep.md): Calibration-based compensation and the scope of output-error and regularization interpretations.

- [`wang2026fade`](../papers/2026-wang-fade.md): Automatic calibration diagnostics for QEP strength, rather than a final-output activation-error certificate.

- [`mardare2016quantitative`](../papers/2016-mardare-quantitative-algebra.md): Established general apparatus; preserve its model assumptions before claiming a new unification.

- [`maron2019invariant`](../papers/2019-maron-invariant-equivariant-networks.md): An invariant coefficient basis is established; transferring it to numerical error requires the actual residual domain and arithmetic.

- [`mixon2023threeproofs`](../papers/2023-mixon-benedetto-fickus.md): Classical frame-potential lower bounds provide algebraic comparators; normalized-column assumptions do not automatically hold for a receiving matrix.

- [`habib2010modular`](../papers/2010-habib-modular-decomposition.md): A module constrains external adjacency; exact grouped numerical moments additionally require the appropriate internal coefficient symmetry.

- [`loukas2019reduction`](../papers/2019-loukas-graph-reduction.md): Restricted spectral approximation and multilevel error control are established; the PSD extension has an explicit nullspace condition.

- [`becker2001dwr`](../papers/2001-becker-rannacher-dwr.md): Target-directed residual weighting is established; full representation formulas were not inspected in this source.

- [`rannacher2003adaptive`](../papers/2003-rannacher-adaptive-fem.md): An adjoint-weighted identity retains a remainder; a practical estimator is not automatically a certified error bound.

- [`granzow2023linearization`](../papers/2023-granzow-linearization-errors.md): Higher-order terms can matter after first-order cancellation; exact two-level estimates require declared reference information.

Additional comparator: [thushara2020backwardaccuracy](../papers/2020-thushara-forward-backward-accuracy.md) — Backward propagation of requested output accuracy already guides intermediate precision. The reviewed extracted formulas are not adopted as certified native transfer functions.

- [`tyree2026safeguards`](../papers/2026-tyree-compression-safeguards.md): Existing composable safety checks; reference and acquisition costs remain explicit.

- [`teuber2025finitecontrol`](../papers/2025-teuber-good-demons-bad-angels.md): Separate robust action availability, actual controller safety and implementation costs.

- [ataei2026conicattention](../papers/2026-ataei-conic-attention-certification.md): Coupled attention certification already has tractability and relaxation-gap theory; distinguish live-observer cost.

- [he2026appendobservational](../papers/2026-he-append-observational-attention.md): Future append observations and merge stability already have a state metric; continuous widths differ from native resource costs.

- [ribar2024sparqattention](../papers/2024-ribar-sparq-attention.md): Missing attention mass is already reassigned to a maintained mean; estimated selection differs from a certificate.

- [vyas2020clusteredattention](../papers/2020-vyas-clustered-attention.md): Query clustering and attention reuse already have approximation bounds and explicit preparation costs.
[Certified Top-k attention](../papers/2025-tzachristas-certified-topk-attention.md): Existing head–tail identity and diameter/variance bounds; mass, tensor error and task accuracy require distinct contracts.

- [`giacobbe2020quantizedrobustness`](../papers/2020-giacobbe-quantized-network-robustness.md): Properties need not transfer from real-valued or higher-precision models.

- [`zhang2024quadapter`](../papers/2024-zhang-quadapter.md): Quantization can be synthesized to preserve a specified property.

- [`tropp2004greedisgood`](../papers/2004-tropp-cumulative-coherence.md): Sparse-support Gram conditioning is established; distinguish it from a sharp comparison between two deterministic precision choices.

- [`sakr2017analytical`](../papers/2017-sakr-analytical-precision.md): Analytical classification-mismatch bounds use explicit noise/linearization assumptions and an estimation pass; they do not establish pointwise deterministic precision order.

- [`mckilliam2014firstkind`](../papers/2014-mckilliam-voronoi-first-kind.md): Structured closest-lattice decoding is an established comparison; preserve rank, basis, feasible-code and source-domain assumptions.

- [`chen2026gptqbabai`](../papers/2026-chen-gptq-babai-geometry.md): Reconstruction geometry and algorithmic equivalence already exist; finite-source comparisons need their own quantifiers and matched code domains.

- [`haghighi2026sencache`](../papers/2026-haghighi-sencache.md): Retain the first-order remainder and sensitivity-estimation premises before transferring quality guarantees.

- [`li2026spectralcache`](../papers/2026-li-spectralcache.md): A full-map Lipschitz bound needs a justified residual-map bridge for additive cache reuse.

### Scale observability after QKV projections

- [Pinned Wan attention source](../papers/2025-diffusers-wan-attention-source.md): Q and K are normalized, but the biased projections, unnormalized V and later residual make scale observable. The path is a negative control for unconditional elimination.
