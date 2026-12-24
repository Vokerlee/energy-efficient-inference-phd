# Related methods across topics

[Reading guide](README.md)

These questions connect fields that use different assumptions. Each link opens the original review with its reading scope. Placement here identifies a comparison to make, without implying equivalence or priority.

## Which records are read again?

[Shared parity](papers/2012-maddah-ali-niesen-coded-caching.md)
and [successive recovery](papers/2016-yu-uncoded-prefetching.md)
give the construction and converse to compare with a memory that
reads all channels at one site. [Knowledge of the query](papers/2024-charpenay-side-information-design.md)
changes what can be stored early. The
[decoder calculation](../notes/core/when-normalization-forces-replay.pdf)
identifies a query through the receiver itself and prices a separate
writable store.

## Which observations preserve a decision?

Compare the order of information, the time it arrives and the legal responses to each observation.

- [Protocol rectangles](papers/2022-pitassi-deterministic-rectangles.md) compare requests against arbitrary interaction when only one side needs the result.

- 2016 · [Information-Theoretic Caching: Sequential Coding for Computing](papers/2016-wang-sequential-coding.md)
- 1953 · [Equivalent Comparisons of Experiments](papers/1953-blackwell-comparison-experiments.md)
- 2026 · [Strong Dominance for Dynamic Signals](papers/2026-whitmeyer-dynamic-signal-dominance.md)
- 2018 · [Group Invariance and Computational Sufficiency](papers/2018-vu-computational-sufficiency.md)
- 1996 · [State Minimization of FSM's with Implicit Techniques](papers/1996-villa-permissive-state-minimization.md)
- 1992 · [Ordinal optimization of DEDS](papers/1992-ho-ordinal-optimization.md)
- 2019 · [Sequential Experimental Design for Transductive Linear Bandits](papers/2019-fiez-transductive-design.md)
- 2009 · [Meaningful aggregation functions mapping ordinal scales into an ordinal scale: a state of the art](papers/2009-marichal-meaningful-aggregation.md)

## How much structure can a measurement recover?

Check the domain, available measurements and ambiguity of the remaining solution set.

- 1964 · [On a combinatory detection problem I](papers/1964-lindstrom-detecting-matrices.md)
- 1966 · [On majorization, factorization, and range inclusion of operators on Hilbert space](papers/1966-douglas-operator-factorization.md)
- 1966 · [A Generalized Solution of the Orthogonal Procrustes Problem](papers/1966-schonemann-orthogonal-procrustes.md)
- 2004 · [An ‘empirical interpolation’ method: application to efficient reduced-basis discretization of partial differential equations](papers/2004-barrault-empirical-interpolation.md)
- 2004 · [Combinatorial characterization of the null spaces of symmetric H-matrices](papers/2004-chen-toledo-null-spaces.md)
- 2017 · [Time for dithering: fast and quantized random embeddings via the restricted isometry property](papers/2017-jacques-dithered-embeddings.md)
- 2020 · [On the Computational Complexity of Linear Discrepancy](papers/2020-li-nikolov-linear-discrepancy.md)
- 2021 · [Directed discrete midpoint convexity](papers/2021-tamura-directed-midpoint.md)
- 2024 · [QArray: a GPU-accelerated constant capacitance model simulator for large quantum dot arrays](papers/2024-vanstraaten-qarray-rounding.md)

The [independent-set count](papers/2017-galashin-postnikov-purity.md)
and [lattice count](papers/2011-dadderio-moci-zonotope.md) agree in
the unimodular case. Check [discrete sums](papers/1993-brickell-saks-vector-sums.md)
and the actual level grids before using either to size a return path.

## How can accuracy be checked?

Separate verifying one property from reconstructing a full output. Identify which operations the verifier pays for.

- 2011 · [Goal-Oriented and Modular Stability Analysis](papers/2011-bientinesi-modular-stability-analysis.md)
- 2016 · [Property Directed Equivalence via Abstract Simulation](papers/2016-fedyukovich-property-directed-equivalence.md)
- 2021 · [Runtime Abstract Interpretation for Numerical Accuracy and Robustness](papers/2021-vedrine-runtime-abstract-interpretation.md)
- 2026 · [Deterministic Verification and Computation of Real Matrix Products Have the Same Arithmetic Exponent](papers/2026-chen-deterministic-product-verification.md)

## Which information must remain available for reuse?

- [Asymmetric function compression](papers/2026-zhang-asymmetric-function-compression.md) defines the joint encoder comparison for information committed before a second operand arrives.

- [Minimal realizations](papers/2010-forney-shortest-basis.md) address the dimension of live state. [Network computation](papers/2014-appuswamy-linear-computation.md) asks whether the available edges can carry the prescribed function. A memory interface constrains which old words are reachable at each write.

Distinguish exact inversion, compression, recomputation and an estimator of a later quantity.

- 2015 · [Gradient-based Hyperparameter Optimization through Reversible Learning](papers/2015-maclaurin-reversible-learning.md)
- 2017 · [The Reversible Residual Network: Backpropagation Without Storing Activations](papers/2017-gomez-reversible-residual-network.md)
- 2019 · [Integer Discrete Flows and Lossless Compression](papers/2019-hoogeboom-integer-discrete-flows.md)
- 2021 · [Dynamic Tensor Rematerialization](papers/2021-kirisame-dynamic-tensor-rematerialization.md)
- 2021 · [A note on precision-preserving compression of scientific data](papers/2021-kouznetsov-precision-compression.md)
- 2021 · [Differentiate Everything with a Reversible Embeded Domain-Specific Language](papers/2021-liu-nilang-numerical-reversibility.md)
- 2021 · [Randomized Automatic Differentiation](papers/2021-oktay-randomized-automatic-differentiation.md)
- 2026 · [Know What You Need: Efficient Activation Checkpointing](papers/2026-ahmed-keap-activation-checkpointing.md)

## Which quantization choices are made before execution?

Locate the codebook, rounding rule, transformation and scale selection in time.

- 1998 · [Quantization](papers/1998-gray-neuhoff-quantization.md)
- 2020 · [Up or Down? Adaptive Rounding for Post-Training Quantization](papers/2020-nagel-adaround.md)
- 2021 · [Optimal Quantization Using Scaled Codebook](papers/2021-idelbayev-scaled-codebook.md)
- 2023 · [GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers](papers/2023-frantar-gptq.md)
- 2026 · [Four Over Six: More Accurate NVFP4 Quantization with Adaptive Block Scaling](papers/2026-cook-four-over-six.md)
- 2026 · [Finer is Better (with the Right Scaling)](papers/2026-schaefer-finer-right-scaling.md)
- 2026 · [ConQuR: Corner Aligned Activation Quantization via Optimized Rotations for LLMs](papers/2026-thrash-conqur.md)

## How do rounding and sampling interact?

Check assumptions about dependence, shared randomness and discontinuities before transferring a variance claim.

- 1967 · [Association of Random Variables, with Applications](papers/1967-esary-positive-association.md)
- 1987 · [Oversampled Sigma-Delta Modulation](papers/1987-gray-oversampled-sigma-delta.md)
- 1992 · [Some Guidelines and Guarantees for Common Random Numbers](papers/1992-glasserman-common-random-numbers.md)
- 2022 · [Adaptive Multilevel Monte Carlo for Probabilities](papers/2022-hajiali-adaptive-mlmc-probabilities.md)
- 2023 · [MLMC techniques for discontinuous functions](papers/2023-giles-discontinuous-mlmc.md)
- 2023 · [A Stochastic Computing Sigma-Delta Adder Architecture for Efficient Neural Network Design](papers/2023-temenos-stochastic-sigma-delta.md)
- 2024 · [Rounding Error Using Low Precision Approximate Random Variables](papers/2024-giles-low-precision-random-variables.md)
- 2026 · [Exploiting Inexact Computations in Multilevel Monte Carlo and Other Sampling Methods](papers/2026-martinek-inexact-multilevel-sampling.md)
- 2026 · [A Second-Moment Theory for Floating-Point Reduction Trees](papers/2026-sao-reduction-tree-second-moments.md)

## What does an implementation measure?

Identify the executed instructions and reproducibility conditions behind a measured quantity.

- 2025 · [Improving Energy Efficiency of Machine Learning Software with an Instruction-Level Dynamic Energy Model for DNN Accelerators](papers/2025-wang-instruction-energy.md)
- 2025 · [Understanding and Mitigating Numerical Sources of Nondeterminism in LLM Inference](papers/2025-yuan-numerical-nondeterminism.md)
