# A Faster Algorithm for Reducing the Computational Complexity of Convolutional Neural Networks

- Citation key: `zhao2018strassenwinograd`.
- Authors: Yulin Zhao; Donghui Wang; Leiou Wang; Peng Liu.
- Publication: Algorithms11(10):159,2018; DOI10.3390/a11100159.
- Primary source: [publisher full text](https://www.mdpi.com/1999-4893/11/10/159).
- Reviewed: 2026-12-01. Focus: Sections2–4: Winograd/Strassen construction and numerical/runtime evaluation.

## Contribution and comparison boundary

The paper applies Strassen to matrices whose entries are transformed
Winograd tiles, with elementwise tile products. It already combines two
fast algorithms and reuses input/weight transforms. Generic hybridization
of Winograd and fast matrix multiplication is therefore established.

Evaluation uses MATLAB CPU execution, VGG-shaped convolutions and random
inputs/weights, with double-precision inputs and single-precision
intermediates in the compared fast paths. Larger batch sizes enable more
partitioning; padding odd dimensions adds work. Layer error measurements
are not complete trained-model task-quality validation.

For runtime integer hardware, compare activation-dependent legal widths,
source observation, additional weight combinations, output fan-out and
fixed K/N padding. The paper's measured CPU runtime does not price those
costs. Its future hardware discussion neither proves our live controller
novel nor closes every hardware-specific variant. Published results were
not reproduced here.
