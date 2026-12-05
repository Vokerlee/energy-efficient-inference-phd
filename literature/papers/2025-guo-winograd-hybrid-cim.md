# A 28nm 244.45TOPS/W Winograd-Standard Fusion Accelerator with Symmetric Hybrid Domain CIM Groups for Edge AI Devices

- Citation key: `guo2025winogradcim`.
- Authors: An Guo; Zhichao Liu; Wentao Zheng; Yutong Zhang; Tianhui Jiao; Fangyuan Dong; Mingzi Wang; Shaochen Li; Zhican Zhang; Yuhui Shi; Xing Wang; Xin Si; Xin Wang; Wenwu Zhu.
- Source: [author manuscript](https://mn.cs.tsinghua.edu.cn/xinwang/PDF/papers/2025_A%2028nm%20244.45TOPSW%20Winograd-Standard%20Fusion%20Accelerator%20with%20Symmetric%20Hybrid%20Domain%20CIM%20Groups%20for%20Edge%20AI%20Devices.pdf).
- Reviewed: 2026-11-24. Status: **full-text focused reading**, three-page manuscript, architecture and component breakdown.
- Publication scope: labeled ASSCC2025; session/paper placeholders remain. Proceedings metadata subsequently verified in the official conference listing and DOI record (refresh2026-12-05).

## Relevance and limits

Reports fabricated hybrid analog/digital CIM with Winograd preprocessing and
advanced output aggregation. Its component breakdown assigns72.2% of power to
post-macro processing. Retraining is used for the reported detector result.
These are source measurements, not reproduced here.

A concrete warning against inferring energy from MAC count: an efficient matrix
core can leave surrounding transforms dominant. Its bit-serial processing,
accumulators and mixed-domain circuit differ from a BF16/FP32 systolic interface.
Partial output-transform acceleration is already architectural prior art.


## Metadata and overlap refresh — 2026-12-05

Published in the2025 IEEE Asian Solid-State Circuits Conference,2–5November;
[DOI10.1109/A-SSCC67472.2025.11349622](https://doi.org/10.1109/A-SSCC67472.2025.11349622).
The [official conference listing](https://epapers2.org/asscc2025/ESR/paper_details.php?paper_id=4111)
and indexed manuscript descriptions were rechecked. This refresh did not obtain
a new visual reading of the figures; the earlier focused-reading status above
is retained as historical evidence. The conference abstract and manuscript
contain differing accuracy figures, so do not silently combine them.

Input sharing, prepared weights, parallel/bit-serial preprocessing, configurable
Winograd/standard paths and inverse-pipeline overlap are hardware precedents.
They do not alone establish autonomous current-input range selection or its
calibration requirements. Pre/inner/post-macro power scopes must be distinguished
from whole-chip and macro efficiency; no fractions transfer to a different array.
The later duplicate entry under `guo2025wsfcim` is consolidated into this original
citation, retaining its earlier review and all topic links.
