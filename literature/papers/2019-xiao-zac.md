# Zac: Towards Automatic Optimization and Deployment of Quantized Deep Neural Networks on Embedded Devices

- Citation key: `xiao2019zac`.
- Authors: Qingcheng Xiao; Yun Liang.
- Publication: ICCAD2019, invited paper.
- Source: [author-hosted primary PDF](https://ceca.pku.edu.cn/docs/20200420154909979394.pdf).
- Reviewed:2026-12-04. Focused primary full-text access: Sections2–3 and4.1; later sections not reviewed here.

## Mechanism and comparison boundary

The framework takes a network, an assigned weight/activation quantization strategy and a target specification. Tensor expressions expose communication, parallelism and implementation choices. Storage and computation types can differ; encoding/decoding is inserted, and redundant conversions can be removed when operations commute with the representation mapping.

Consequently, separating stored activations from computation types and optimizing conversion placement are established compiler ideas. They cannot alone establish novelty for a runtime representation/precision scheme. This focused reading does not identify a live current-block error-statistic controller, a later-query preservation theorem, or support for arbitrary transformation/quantization reordering. No results were reproduced; reported deployment improvements are not transferable estimates for another on-chip memory system.
