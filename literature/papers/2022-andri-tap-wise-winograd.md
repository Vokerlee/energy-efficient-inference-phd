# Going Further With Winograd Convolutions: Tap-Wise Quantization for Efficient Inference on 4x4 Tiles

- Citation key: `andri2022tapwise`.
- Authors: Renzo Andri; Beatrice Bussolino; Antonio Cipolletta; Lukas Cavigelli; Zhe Wang.
- Publication: MICRO 2022; reviewed version `2209.12982v1`.
- Source: [full text](https://arxiv.org/html/2209.12982v1).
- Reviewed: 2026-11-24. Status: **full-text focused reading**, Sections III–IV, especially Listing 1 and producer/consumer rates.

## Contribution and relevance

Combines tap-wise power-of-two quantization with dedicated Winograd transforms
and software-managed matrix/vector/memory pipelines. Its quantization uses
training/calibration; it does not establish current-block, calibration-free
selection. Input-transform throughput, output-buffer capacity, fractal layouts
and transformed-weight delivery are explicit design constraints.

## Comparison boundary

A strong hardware comparator: adding Winograd to im2col or moving quantization
into a transform engine is insufficient as a novelty claim. Reproduce its
rate-matching logic before attributing savings to fewer products. Reported
hardware results are source claims, not independently reproduced here.


## Feeder comparison refresh — 2026-12-05

SectionsIV-B1–IV-B2 explicitly compare row-wise and tap-wise resource/bandwidth
tradeoffs. Sharing input reads across simultaneous taps requires parallel
transform resources; it is not free throughput. The output path favors row-wise
processing because repeatedly reading INT32 intermediates is expensive.
Diagonal staging, token synchronization and simultaneous source/weight/output
rate matching are existing architectural mechanisms. Therefore a finite source
cache witness must be combined with transform resources and output service
before it can support an accelerator-level benefit. This refresh adds no
reproduction or new visual inspection of figures.

## Intermediate width and retention refresh — 2026-12-06

Re-read primary SectionIV-B1 and TableI. The design explicitly minimizes
intermediate bit widths and describes retaining first-stage results in registers
before the second separable stage, with alternative resource/latency choices.
Separable caching and range-based width minimization are therefore established
hardware controls. A different live metadata-bound representation still needs
its own packing, bank service, lifetime and complete cost comparison; neither
retaining a column nor reducing its declared width establishes novelty alone.

## Explicit output-service threshold, refreshed — 2026-12-08

Focused primary rereading of SectionIV-B2 and SectionV-B3 makes the rate-matching
baseline concrete. The output engine runs up to16 channel transforms in parallel.
Its row-wise alternatives require10 or6 cycles per transform; matching the
matrix producer requires at least192 or96 input channels, respectively, in that
architecture. The fast engine is selected because many layers have fewer than
192 input channels. These thresholds depend on that producer's fractal geometry
and memory bandwidth; they are not thresholds for another matrix interface.

This directly constrains comparisons using a general vector unit: price a
rate-matched dedicated output engine as a strong existing alternative. A large
sum of vector additions does not establish an unavoidable bottleneck or a new
transform accelerator. Source/weight delivery and retained-output bandwidth
remain part of the comparison. No independent hardware reproduction is added.
