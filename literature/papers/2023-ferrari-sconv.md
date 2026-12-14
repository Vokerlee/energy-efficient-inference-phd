# Advancing Direct Convolution using Convolution Slicing Optimization and ISA Extensions

- Citation key: `ferrari2023sconv`.
- Victor Ferrari; Rafael Sousa; Marcio Pereira; João P. L. de Carvalho; José Nelson Amaral; José Moreira; Guido Araujo.
- arXiv:2303.04739v1, 8 March 2023.
- [Primary text](https://arxiv.org/pdf/2303.04739v1).
- Reviewed 14 December 2026: Sections 2.2, 6.1–6.3 and focused 7.4–7.5 discussion. Code and measurements not reproduced.

## Strong preparation baseline

SConv expands input tiles on demand and uses vector shifts to reuse loaded
values for unit-stride packing. Filters are prepared separately, without the
input-like spatial replication. Pointwise convolution bypasses im2col.

Input packing, cache blocking and ISA layout must be included when comparing
convolution paths. A full materialized im2col tensor is a weak sole baseline.
The x86 and POWER10 results do not measure another accelerator; neither fewer
logical products nor faster matrix arithmetic determines total execution cost.
