# 05 — Runtime outliers and selective precision

Additional comparator: [Sign–magnitude geometry](../papers/2026-dong-sign-magnitude-geometry.md) — Delocalization and outlier assumptions constrain transfer.

Additional comparator: [Quamba2](../papers/2025-chiang-quamba2.md) — Prepared grouping and precision search supply concrete SSM selective-precision controls.

Additional comparator: [machgen2026openvc](../papers/2026-machgen-open-vc-attention.md) — Pinned ExpCast implementation, traversal and paid value repair; private captures and source-specific Q/K sensitivity diagnostics.

Additional comparator: [du2026bitdecoding](../papers/2026-du-bitdecoding-fp4.md) — Prepared key/threshold parameters combine with live probability and key-scale decisions; dual query products and native FP4 costs remain explicit.

Additional comparator: [he2026decoattention](../papers/2026-he-deco-attention.md) — Runtime principal-residual correction is appended to the same MMA; sampled Gram matrices, projections and eigensolver are paid preparation.

Additional comparator: [zhang2025sageattention2](../papers/2025-zhang-sageattention2.md) — Runtime INT4/FP8 attention, instruction-layout quantization and separate FP32 accumulation.

Additional comparator: [6Bit-Diffusion](../papers/2026-su-sixbit-diffusion.md) — Calibrated previous-block-change predictor, live NVFP4/INT8 routing, outlier refresh and residual caching.

Reviewed: **2026-11-08**. Five primary full-text focused notes. Focus:
activation-driven decisions, retaining weight handling as a controlled baseline.

## Evidence and the scope of an outlier

[LLM.int8()](../papers/2022-dettmers-llm-int8.md) establishes selective
higher-precision feature computation. [OliVe](../papers/2023-guo-olive.md)
shows a different route through local lossy encoding.
[MicroScopiQ](../papers/2025-ramachandran-microscopiq.md) is useful hardware
background, but its weight mechanism must not be mislabeled runtime activation
adaptation.

[SVDQuant](../papers/2025-li-svdquant.md) provides a low-rank correction
comparison. [SharQ](../papers/2026-meng-sharq.md) is particularly close to
our interests: online sparse/dense decomposition already has an implemented
baseline, including generation workloads.

An outlier can mean a rare value, a large magnitude relative to its group,
a recurrent exceptional channel, or a value whose quantization strongly affects
an output. These definitions are not interchangeable. A magnitude test is
hardware-friendly, but its relation to model sensitivity needs evidence.

## Compare mechanisms, not just thresholds

[Outlier Suppression+](../papers/2023-wei-outlier-suppression-plus.md)
is a required baseline for shifts, scales and their migration across linear
and residual paths. The [mixed-reader construction](../../research/program/derivations/reader-aware-representation.md)
must justify its extra graph and service analysis beyond that established transformation.

| Mechanism | Work retained | Main hardware question |
|---|---|---|
| Promote the entire tile | One regular higher-precision operation | How often does one value force promotion? |
| Separate feature dimensions | Dense main path plus selected features | Packing and gathering cost |
| Sparse exception correction | Dense low-bit path plus exceptional residual | Pattern support, metadata, and scatter/reduction |
| Local outlier/victim encoding | Aligned representation with sacrificed values | Quality loss from victims |
| Low-rank branch | Low-bit residual plus compact dense correction | Projection/fusion cost and rank occupancy |
| Sparse backbone plus dense residual | Two low-bit paths | Preparation, supported sparsity, and duplicate work |

This table is a design comparison, not a claim that every mechanism is suitable
for the same hardware.

## A precise decomposition for experiments

An algebraic activation split A = A_base + A_exception gives:

```text
A*W = A_base*W + A_exception*W
```

After quantization, define each residual relative to the representation actually
used. A residual formed before rounding generally does not correct the same
error as a residual formed after rounding. Both branches may introduce further
error.

Exact algebra does not make execution free. Charge for detection, mask
construction, packing, storage, conversion, extra matrix operations, result
alignment, and accumulation. Match final model quality.

## Fixed-size systolic consequences

Element-wise exceptions do not automatically form efficient matrix blocks.
A few exceptions spread across many columns can require many nearly empty
physical operations. Compare per-tile promotion, channel/block grouping, and
pattern-constrained masks using the same physical array modes.

Bound queue capacity and the number of exceptions per group. If that bound is
exceeded, specify whether the hardware promotes, replays, or spills. Include
this path in typical and adverse-input cost, rather than assuming an unlimited
exception engine.

Dense low precision plus sparse higher precision is therefore one candidate,
not the definition of outlier handling. SharQ is an important counterexample to
that narrow framing.

## Proposed first comparison

Use a current-group magnitude detector as the simple reference, then compare
percentile/tail-count, normalized-range, and history-based detectors under the
same state and latency budget. The latter mechanisms are experimental
candidates, not established improvements.

Measure missed consequential values, unnecessary promotions, exception
dispersion, fallback frequency, and complete-network quality. Use input
sequences that change distribution to test detector stability. Any sensitivity
information from a reference model belongs in offline analysis unless its
runtime acquisition cost is included.

A useful research question is whether a causal bounded-cost detector can
achieve a better complete-model quality–energy trade-off than these baselines.
This review does not establish its novelty or feasibility.

## Temporal differences as a separate comparison

Supplement reviewed **2026-11-14**. [Ditto](../papers/2025-kim-ditto.md)
classifies temporal differences for low/full-width execution and zero skipping.
Such a residual is a change from stored history, not the exceptional-value
residual of an outlier decomposition.

[EXION](../papers/2025-heo-exion.md) reuses selected outputs, while
[SQ-DM](../papers/2025-fan-sq-dm.md) changes activations through ReLU fine-tuning.
[Cambricon-D](../papers/2024-kong-cambricon-d.md) remains a publisher-abstract
record pending full text. Compare these interventions separately from outlier
routing so that retained state, model changes, and approximation are visible.

## Spectral decomposition comparison

Supplement reviewed **2026-11-15**. [SpecQuant](../papers/2025-zhao-specquant.md)
adds a Fourier-derived decomposition comparator. Keep its branch execution and
reconstruction costs explicit; reconcile its allocation descriptions before
treating it as evidence of autonomous runtime precision control.

## Search and limits

Web discovery on **2026-11-08** covered LLM.int8, OliVe, MicroScopiQ,
SVDQuant, and SharQ. Full texts were inspected for the exception definition,
decomposition, implementation, and quality conditions. Source versions are
recorded in the notes.

The evidence is LLM/diffusion-heavy. Portability to CNN/video operators needs
experiments. No new detector or energy result has been evaluated.

## Spare-slot precision already has hardware precedent

Supplement reviewed **2026-11-23**. [OverQ](../papers/2021-zhao-overq.md) places
extra activation bits in neighboring zero slots and routes them through a
weight-stationary array. Its evaluated clipping thresholds use profiled data.
A new live short-window rule must differ in its selection, representation or
execution mechanism; substituting deterministic padding for ReLU zeros alone
is insufficient evidence of a new approach.

## Receiver-sensitive video cache errors

Reviewed **2026-12-01**. [QuantWM: Temporally Consistent 2-Bit KV Cache Quantization for Video World Models](../papers/2026-zhao-quantwm.md): QuantWM is a relevant abstract-only sensitivity/compensation comparator.

## Understanding LLM Quantization through Activation-Guided Compensation and Orthogonal Residuals — 2026-12-02

[Canonical review](../papers/2026-narita-activation-guided-residuals.md). Exact compensation/residual split and second-moment scaling; backpropagation-free preparation still uses calibration. Reading scope and preparation/runtime distinctions are recorded there.


## Activation-guided residual refinement — 2026-12-03

[DecDEC](../papers/2025-park-decdec.md): see the canonical review for the
implementation contract and transfer limits.

- [`chang2025inputerrors`](../papers/2025-chang-input-quantization-errors.md): residual sensitivity and normalization; runtime transfer requires a separate contract.

[LSQ+](../papers/2020-bhalgat-lsq-plus.md): see the canonical review for skewed activation ranges, prepared offsets and runtime-transfer limits.

[shi2026hatq](../papers/2026-shi-hatq.md): Folded transform normalization; distinguish live PTQ ranges, prepared strategies and deployment overhead.

[batcher1968sorting](../papers/1968-batcher-sorting-networks.md): Static comparator networks for bounded statistics ordering; compare width, routing and state, not only node count. See the canonical review for reading scope and transfer limits.

[valsalam2013sorting](../papers/2013-valsalam-sorting-networks.md): Comparator-count minimization and historical stronger small-network controls; no current optimum or device-PPA claim. See the canonical review for reading scope and transfer limits.

[OrbitQuant: Data-Agnostic Quantization for Image and Video Diffusion Transformers](../papers/2026-lee-orbitquant.md): Calibration-free normalized/rotated codebooks with live token norms; reported products dequantize to BF16, and dynamic AdaLN has a separate path. Reading scope and limits are in the canonical review (2026-12-04).

[M2XFP: A Metadata-Augmented Microscaling Data Format for Efficient Low-bit Quantization](../papers/2026-hu-m2xfp.md): Online activation refinement, packed metadata and explicit systolic decoder/PE/encoder support. Reading scope and transfer limits are in the canonical review (2026-12-05).

[Rethinking Asymmetric Quantization: Hidden Symmetry in Vision Model Weights](../papers/2026-mori-dasq.md): Dense/additive sparse weight quantization and FPGA evaluation are existing; distinguish prepared outliers from live source routing. Reading scope and limits are in the canonical review (2026-12-05).

[S2D: Selective Spectral Decay for Quantization-Friendly Conditioning of Neural Activations](../papers/2026-chavan-spectral-decay.md): Training-time selective spectral conditioning for activation outliers; compare model families and avoid transferring spectral correlations into live guarantees. Reading scope and limits are in the canonical review (2026-12-05).

[Hardware-Friendly Quantization via Outlier Scaling in Convolution-Attention-Based Hybrid Networks](../papers/2025-kim-hybrid-outlier-scaling.md): Abstract-level hybrid vision PTQ/outlier scaling and objective-based power-of-two approximation comparator; runtime implementation unread. Reading scope and limits are in the canonical review (2026-12-05).


- Refreshed2026-12-05: [HyQ](../papers/2024-kim-hyq.md) combines calibrated
  receiving-error scaling with an integer softmax path; its component RTL
  evaluation is not whole-network energy or autonomous runtime adaptation.

Additional comparator: [MosaicQuant / ZipperQuant](../papers/2026-hu-mosaicquant.md).


## LUT preparation and live correction boundary — 2026-12-06

[OASIS](../papers/2026-wu-oasis.md) combines prepared centroids with live
hardware outlier detection and compensation; do not classify the full system
as offline. [Omni-LUT](../papers/2026-tsai-omni-lut.md) is screened only,
so its detailed runtime contract remains an explicit full-text follow-up.

[QUQ](../papers/2024-geng-quadruplet-uniform-quantization.md) supplies a
fixed-length fine/coarse alternative to explicit outlier metadata, with
calibrated range parameters and hardware decoded-product shifts.

Additional comparator: [koo2024opal](../papers/2024-koo-opal.md).

[Oiso](../papers/2026-zou-oiso.md) separates prepared thresholds from live aligned dual-exponent encoding; compare regular delivery with sparse-repair state.

[OffQ](../papers/2026-wang-offq.md) uses calibrated rotations/grouping and online offset absorption; recentering alone is insufficient novelty.

[LT-OAQ](../papers/2025-xu-ltoaq.md) combines learned thresholds, online outlier coding and systolic PE fusion; compare training policy and live hardware separately.

- [RoMeo](../papers/2026-zhang-romeo.md): rotations plus dynamic exceptional-token handling; abstract/artifact evidence, full method and hardware transfer costs pending.

- [SignRot](../papers/2026-gim-signrot.md): Prepared sign alignment plus asymmetric activation quantization; single-pass calibration and online sign-flip boundary.

- [VisionMX](../papers/2026-cohen-visionmx.md): Primary AAC calibration objective reviewed; prepared channel correction is distinct from dynamic block scales.

- [QuantDemoire](../papers/2025-chen-quantdemoire.md): Sampling-based activation ranges and frequency-aware image restoration calibration; revised2026 abstract checked.

- [ORQ-ViT](../papers/2025-he-orq-vit.md): ViT outlier decomposition and dequantization overhead; publisher excerpts/DOI metadata, full text pending.

- [BSDiT](../papers/2026-wang-bsdit.md): Diffusion-specific rotation/quantization hardware comparator; screened abstract only, exact runtime policy unresolved.

- [ATRQ](../papers/2025-cai-atrq.md): Embedded mixed-range records, split outlier PE and accumulator comparator; screened abstract, exact policy/format pending.

- [BSViT accelerator](../papers/2024-wang-bsvit.md): Patch precision and dense/sparse bit-serial hardware; screened abstract, exact policy and code domains pending.

- [MoBiQuant](../papers/2026-wang-mobiquant.md): Learned runtime weight-slice routing; distinguish activation control, preparation and conditional residue guarantees.

- [CentriQ](../papers/2026-jovanovic-centriq.md): live mean/range estimation with original-weight rank-1 restoration.

- [Fixed-point smoothing](../papers/2026-lam-fixed-point-smoothing.md): calibrated group interactions, distinct from live control.

## Precision gating comparison — 2026-12-08

[Precision Gating](../papers/2020-zhang-precision-gating.md) is a direct
comparator for bit decomposition and live refinement; learned gates differ from
calibration-free control. Retention and hardware scheduling require pricing.

- [MixDiT](../papers/2025-kim-mixdit.md): Prepared mixed-MX allocation, channel reorder and precision-flexible systolic execution; simulator-based hardware comparison.

- [GLU activation spikes](../papers/2025-yang-glu-activation-spikes.md): calibrated module exclusions and prefix KV preparation; no automatic transfer to spatial gated FFNs.

- [`ding2026coquant`](../papers/2026-ding-coquant.md): Calibrated weighted-PCA subspaces optimize an approximate expected-error surrogate.

Representation-symmetry comparator: [GaugeQuant](../papers/2026-bento-gaugequant.md) learns rotations during training; full-precision invariance is distinct from quantized-family equivalence.

Affine-format baseline: [Jacob et al.](../papers/2018-jacob-integer-quantization.md)
separate zero-point corrections from the core integer matrix product.
The [matched comparison](../../research/program/derivations/affine-baseline-equivalence.md)
distinguishes this established mechanism, free origins and multi-reader analysis.
