# DVD-Quant: Data-free Video Diffusion Transformers Quantization

- Citation key: `li2026dvdquant`.
- Authors: Zhiteng Li; Hanxuan Li; Junyi Wu; Kai Liu; Haotong Qin; Linghe Kong; Guihai Chen; Yulun Zhang; Xiaokang Yang.
- Source: [primary record](https://proceedings.iclr.cc/paper_files/paper/2026/hash/3bd28dd5cc4e15f9e019da13cc0c4844-Abstract-Conference.html).
- Reviewed2026-12-07: **official conference abstract; full method/evaluation pending**. No code/results reproduced.

## Mechanism, relevance and limits

The official ICLR2026 abstract combines bounded-init grid refinement, auto-scaling rotated quantization and delta-guided bit switching for video diffusion transformers. Data-free quantization and adaptive bit allocation therefore already have direct generative-model precedent.

This is a mandatory comparator before claiming that calibration-free activation scaling or combining several precision mechanisms is itself new. The abstract does not resolve how switching thresholds are prepared, which statistics are live, their granularity or hardware cost. Do not classify all adaptation as offline, or infer a per-vector hardware controller, without reading the full algorithm and supplement. Reported speedup is not an energy measurement for our matrix/data-flow architecture. No implementation or result was reproduced.
