# 09 — Adaptive low-rank activation computation

Additional comparator: [Low-rank certification information](../papers/2026-liu-low-rank-certification-information.md) — Validation reuse and stopping costs have explicit oracle and candidate-independence assumptions.

Additional comparator: [Quadratic-form sketches](../papers/2015-andoni-sketching-quadratic-forms.md) — Prepared PSD summaries and the query/guarantee model are existing foundations for receiving-energy observations.

Additional comparator: [he2026decoattention](../papers/2026-he-deco-attention.md) — Runtime principal-residual correction is appended to the same MMA; sampled Gram matrices, projections and eigensolver are paid preparation.

Reviewed: **2026-11-08**. Four additional focused sources plus shared
outlier/low-rank execution evidence.

## Distinguish the possible directions

- **Weight factorization:** replace a fixed matrix by smaller factors.
- **Activation projection:** represent current features in a smaller subspace.
- **Adaptive rank:** select how much of a prepared representation to execute.
- **Online basis discovery:** find a new subspace from current activations.

These have different costs and model requirements.
[RaNA](../papers/2025-garcia-rana.md) and
[NA-LR](../papers/2025-wang-noise-adaptive-low-rank.md) establish adaptive-rank
prior art. [Randomized decomposition](../papers/2011-halko-randomized-decompositions.md)
provides an algorithmic reference for discovery costs.

[SVDQuant](../papers/2025-li-svdquant.md) is a relevant low-rank correction
baseline; [Palu](../papers/2025-chang-palu.md) is a memory-oriented contrast.

## A concrete activation-projection example

For A[M,K], W[K,N], and an orthonormal basis P[K,r], an illustrative
approximation is:

```text
A*W ~= (A*P) * (P^T*W)
```

With a fixed P, projected weights can be prepared offline. Ignoring setup and
hardware inefficiency, runtime multiplication work changes from M*K*N to
M*r*(K+N). This is an algebraic cost comparison, not a measured speedup.

If P changes per input or block, P^T*W generally must change too. Treating it
as precomputed would hide runtime work. Online SVD/range finding also requires
passes, workspace, and arithmetic; it is not a free statistic.

## Why nested ranks are an attractive first experiment

A fixed ordered basis can support a discrete prefix of ranks. This separates
rank selection from expensive basis rediscovery and can preserve precomputed
weight projections.

However, choosing rank after computing every projected component saves only
later work. Define what the selector observes before omitted components would
have been computed. Learned rank selection, offline layer sensitivity, and
current activation measurements are different baselines.

Moving a projection through an arbitrary nonlinearity is not an exact
transformation. Place approximations at explicitly defined operator boundaries.

## Systolic mapping

Two smaller GEMMs may use more physical operations or temporary traffic than
one well-utilized dense GEMM. Ranks below a physical reduction/output granule
may not reduce cycles. Compare ranks aligned to actual hardware modes, including
padding and rank-transition costs.

Track projection outputs, prepared-weight storage, accumulation, and possible
fusion. A good logical rank is not necessarily a good physical shape.

## Evaluation and sequencing

This should be a separate bounded pilot after the basic intervention/runtime
contract exists:

1. measure activation spectra offline as exploratory evidence;
2. compare fixed ranks and fixed bases with the unchanged dense baseline;
3. introduce causal rank selection;
4. consider basis adaptation only if its complete cost appears recoverable.

Measure full-model quality, physical work, intermediate traffic, and sensitivity
to changed input distributions. Captured singular-value energy is a local
approximation metric, not a task-quality guarantee.

Separate post-training approximations from retrained/adapted models. A
quantization combination can be investigated later, after establishing the
low-rank mechanism's independent value.

## Spectral representation versus rank selection

Supplement reviewed **2026-11-15**. [SpecQuant](../papers/2025-zhao-specquant.md)
is a spectral-decomposition contrast, not interchangeable with SVD rank
selection. Before comparison, specify the represented object, preparation,
retained components, and actual branch computation; neither spectral energy
nor low rank alone proves a useful inference trade-off.

## Search and limits

Web searches on **2026-11-08** covered adaptive rank allocation/RaNA,
noise-adaptive low-rank diffusion, randomized matrix decompositions, and Palu.
Full-text focus: when factors are prepared, what changes online, and which
costs are included.

The corpus is deliberately small and mechanism-oriented. It does not establish
novelty for activation-subspace execution or prove a net energy benefit.
NA-LR is workshop-scale evidence; Palu's memory objective differs from our
compute-intensive target. No low-rank experiment has been run.

## Coordinated activation rounding and reusable source copies

Focused supplement **2026-11-24**. [Product-aware rounding](../papers/2026-sao-product-aware-rounding.md)
already coordinates dynamic rounding through receiving-product geometry. Its
Section8.2 explicitly isolates shared activation copies across output blocks;
separate per-block low ranks do not solve that reuse problem. Reduced-state
feedback needs independent accuracy, tail-error and full-network validation.
[AQuant](../papers/2023-li-aquant.md) instead learns shared border parameters
from calibration. Runtime execution and parameter preparation must be separated.

## Residual-conditioned repair comparison, 2026-12-01

[ResCom](../papers/2026-yang-rescom.md), Sections 3.1–3.4, adds an output-aware
low-rank correction driven by live activation rounding residuals. The fit is
calibrated; inference still executes two smaller products and retains factors.
Compare those costs against the physical K/N array, scalar units and memory
schedule. Reusing discarded information alone is already a reconstruction idea.


## Data-aware transforms versus live parameter selection

[WUSH](../papers/2026-chen-wush.md), focused review2026-12-01, prepares
block transforms from calibration moments, then applies them online in a
fused dense-transform/quantization kernel. This is relevant prior art for
output-aware transforms. Its GPU overhead does not establish a cheap live
controller or free extra matrix products on another architecture.

## Temporal correction with projected history

Reviewed **2026-12-01**. [LightVAE: Towards Compact and Efficient Video Autoencoders](../papers/2026-gu-lightvae.md): LightVAE already combines temporal low-rank correction and projected-history caching.

## Online low-rank feature-cache compression

Reviewed **2026-12-01**. [LRQ-Cache: Compressing Feature Caches in Video Diffusion via Low-Rank Approximation and Quantization](../papers/2026-yao-lrq-cache.md): LRQ-Cache requires online factorization and reconstruction products.

- [`qin2025lowrankwinograd`](../papers/2025-qin-low-rank-winograd-3d.md): Final2025letter plus supplement combine trained low-rank3D Winograd updates, coordinate-column sparsity and compact ARM inference. Do not equate arithmetic-reduction ratios with hardware cycles.

[buratti2026trewa](../papers/2026-buratti-trewa.md): Live attention-entropy-guided wavelet token reduction; distinguish batch-dependent policy from local matrix-input coding. Access and transfer limits are in the canonical review.

[S2D: Selective Spectral Decay for Quantization-Friendly Conditioning of Neural Activations](../papers/2026-chavan-spectral-decay.md): Training-time selective spectral conditioning for activation outliers; compare model families and avoid transferring spectral correlations into live guarantees. Reading scope and limits are in the canonical review (2026-12-05).

- [`ning2019deepreuse`](../papers/2019-ning-deep-reuse.md): Online centroid-product reuse; source similarity, clustering and cache overhead are explicit controls.

- [`cicek2022generalreuse`](../papers/2022-cicek-general-reuse.md): Hardware LSH similarity discovery, centroid caches and streaming unfolding already support computation reuse.

- [`wang2026arhq`](../papers/2026-wang-arhq.md): Compare prepared residual geometry with live observations and actual output quality; reading limits are in the canonical review.

- [`song2026kliquant`](../papers/2026-song-kli-quant.md): Compare prepared residual geometry with live observations and actual output quality; reading limits are in the canonical review.

- [SPEAR](../papers/2026-liu-spear.md): Input-adaptive compensation, prepared placement and phase-aware execution; not a free pre-projection skip certificate.

- [Quant Experts](../papers/2026-jia-quant-experts.md): Residual-weighted live routing; distinguish expert selection from certified omission and analytical hardware estimates.

- [AquaPIC](../papers/2026-anonymous-aquapic.md): Input-wise correction prefetching lead; abstract-only screen with primary-access limitation.

- [vyas2020clusteredattention](../papers/2020-vyas-clustered-attention.md): Query clustering and attention reuse already have approximation bounds and explicit preparation costs.

- [`donoho2003nmf`](../papers/2003-donoho-nmf-geometry.md): Positive factorization already has a cone geometry; stability and source-update cost need separate analysis.

## Spectral compression and relative receiver tolerance

[Fan and Pall](../papers/1957-fan-pall-hermitian-compression.md)
characterize attainable spectra of real symmetric compressions.
This supplies the mathematical control for choosing an observed
subspace. A relative accuracy test can depend on both extremal
eigenvalues of the unseen part, whereas an absolute energy bound
uses its maximum. The reachable source set, observation cost and
available service window remain separate.
