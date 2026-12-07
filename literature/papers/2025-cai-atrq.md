# Adaptive Two-Range Quantization and Hardware Co-Design for Large Language Model Acceleration

- Citation key: `cai2025atrq`.
- Authors: Siqi Cai; Gang Wang; Wenjie Li; Dongxu Lyu; Guanghui He.
- Publication: IEEE Journal on Emerging and Selected Topics in Circuits and Systems15(2),272–284,June2025; DOI10.1109/JETCAS.2025.3562937.
- Sources: [publisher record](https://ieeexplore.ieee.org/document/10971983/); [Crossref metadata](https://api.crossref.org/works/10.1109/JETCAS.2025.3562937); [indexed abstract mirror](https://profile.eurekamag.com/research/100/101/100101570.php).
- Reviewed:2026-12-07. **Primary bibliographic metadata plus secondary indexed abstract only**. Full text unavailable; no implementation or results reproduced.

## Screened mechanism and comparison boundary

The abstract describes grouped two-range coding with an embedded identifier, an outlier-bit-split PE, a decoder and a reconfigurable local accumulator. It explicitly addresses alignment and accumulation overhead. This is relevant prior hardware for regular mixed-range records and split outlier execution.

The abstract leaves the range-selection/calibration algorithm, live control, supported code domains, identifier placement, precision semantics and scheduling unresolved. “Adaptive” alone does not establish a calibration-free current-activation policy; conversely, an unavailable policy is not evidence that the hardware is purely offline.

Compare exact code/packet semantics, decoder service and accumulator traffic before claiming a new fixed-record sparse-HIGH representation. Generic split-bit arithmetic or an embedded tag is insufficient novelty. Reported speed and energy gains remain the authors' abstract claims and do not provide costs for our systolic array. See also the same group's [BSDiT](2026-wang-bsdit.md), which targets diffusion transformers.
