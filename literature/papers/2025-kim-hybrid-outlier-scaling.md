# Hardware-Friendly Quantization via Outlier Scaling in Convolution-Attention-Based Hybrid Networks

- Citation key: `kim2025outlierscaling`.
- Authors: Nam Joon Kim; Hyun Kim.
- Publication: IEEE ICCE 2025, 1–3; DOI:10.1109/ICCE63647.2025.10930053.
- Sources: [IEEE record](https://ieeexplore.ieee.org/document/10930053), [verified DBLP metadata](https://dblp.uni-trier.de/rec/conf/iccel/Kim025.html), [secondary reproduced abstract](https://digit-uat.eurekamag.com/research/095/960/095960774.php).
- Reviewed: 2026-12-05. **Metadata plus secondary abstract only**. IEEE access was blocked by a JavaScript challenge; full text not read.

## Contribution and relevance

The reproduced abstract describes post-training quantization for hybrid
convolution/attention vision models, outlier scaling in bottleneck blocks and
an objective-based power-of-two approximation intended to replace floating
multiplication with shifts. It is a relevant comparator for outlier handling
and the cost of applying scale factors.

## Comparison boundary

Outlier scaling plus shift-friendly factors is not sufficient as a novelty
claim. The available evidence does not establish calibration requirements,
live range tracking, per-block decision costs, matrix-array mapping or a
hardware implementation. These remain questions for full-text inspection;
neither the title nor a power-of-two factor establishes autonomous hardware
adaptation or measured energy savings. No results were reproduced.
