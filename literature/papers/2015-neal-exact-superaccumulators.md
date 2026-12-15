# Fast Exact Summation Using Small and Large Superaccumulators

- Citation key: `neal2015superaccumulators`.
- Author: Radford M. Neal.
- Version inspected: arXiv:1505.05571v1, submitted 21 May 2015.
- [Primary manuscript](https://arxiv.org/pdf/1505.05571v1).
- Reviewed 15 December 2026: focused small-accumulator description and Figure 3,
  large-accumulator description and Figure 4, and squared-norm/dot-product
  discussion near Figures 10–11. Supplemental implementation, full performance
  study and numerical reproduction were not audited.

## Existing mechanism

The software methods retain exact sums through overlapping integer chunks,
periodic carries and exponent-indexed partial accumulators. Initialization,
carry propagation, transfers and final rounding have explicit costs. An exact
retained sum and its rounded floating export are different interfaces.

The norm and dot-product examples sum products that were first rounded to
binary64. Exact accumulation therefore does not automatically make those
products exact.

## Relevance and limits

This is prior for exact energy counters and deferred normalization. A BF16
squared-error observer still needs its own product-width, exponent-range,
retention and query analysis. CPU timings do not establish accelerator
throughput or energy. A small serialized result does not price the wider
working accumulator. Existing [parallel reduction](2015-collange-parallel-reproducible-reduction.md)
and [binned summation](2020-ahrens-reproducible-summation.md) reviews remain
complementary.
