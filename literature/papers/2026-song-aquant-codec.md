# AQuant: Repurposing CODEC for VLM Acceleration via Adaptive Quantization

- Citation key: `song2026aquantcodec`.
- Authors: Zhuoran Song; Chunyu Qi; Jian Weng; Xiaoyao Liang; Haibing Guan.
- Publication: ISCA2026,1417–1431; DOI10.1109/ISCA66397.2026.00106.
- Sources: [publisher record](https://ieeexplore.ieee.org/document/11617936/); [author publication list](https://songzhuoran.github.io/); [official conference program](https://www.iscaconf.org/isca2026/program/); [indexed abstract mirror](https://eurekamag.com/research/109/525/109525129.php).
- Reviewed:2026-12-07. **Primary bibliographic metadata plus secondary indexed abstract only**. IEEE access returned a JavaScript verification page; author lists supplied no accessible paper. No full-text reading or reproduction.

## Screened mechanism and comparison boundary

The abstract describes differences between similar visual tokens, exponent-based similarity detection, repurposed video-CODEC operations and a mixed-precision NPU. Narrower difference distributions support dynamic quantization. This directly overlaps broad proposals to combine online similarity, smaller activation ranges and existing hardware support.

The full algorithm is needed to determine reference-token selection, reconstruction products, activation retention, calibration, precision policy and scheduling costs. Exponent similarity must not be assumed to bound receiving-matrix error. Delta coding also needs reference traffic and reconstruction accounting; compressed input differences alone do not prove reduced matmul energy.

Keep this paper distinct from [AQuant activation rounding](2023-li-aquant.md): the name is shared, but authors, mechanism, publication and evidence are different. Reported speedups are not transferred to our array, buffers or workloads. No inference about equivalence to our bounded-carry controller follows from the abstract.
