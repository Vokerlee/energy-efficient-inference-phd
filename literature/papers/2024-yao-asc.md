# ASC: Adaptive Scale Feature Map Compression for Deep Neural Network

- Citation key: `yao2024asc`.
- Authors: Yuan Yao; Tian-Sheuan Chang.
- Publication: IEEE TCSI71(3),1417–1428,2024; DOI `10.1109/TCSI.2023.3337283`.
- Source: [author version](https://arxiv.org/abs/2312.08176v1); [full text](https://arxiv.org/html/2312.08176v1).
- Reviewed: 2026-12-04. Status: **full-text focused reading**.
- Reading focus: SectionsII-C–H,III-A–C and IV-B/C. No reproduction.

## Mechanism and relevance

ASC records block endpoints and independent value indices. Cubical spatial/
channel blocks expose locality. At runtime, linear and log-linear interpolation
are evaluated; live L1 reconstruction loss chooses their representation.
Endpoint search retains the block in a queue. Shifted interpolation thresholds
reduce encoder hardware cost. Variable-rate mode additionally compresses zeros.

## Transfer limits

Optional channel reordering is prepared offline; endpoint-mode selection and
live interpolation selection are distinct. The reported28nm implementation
does not validate our array or energy model. Compression/decompression is not
direct matrix execution on indices. This is hardware precedent for current
ranges, outlier-sensitive representation selection and lightweight loss
observers, rather than an offline-only algorithm.
