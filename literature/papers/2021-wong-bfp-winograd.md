# Low Bitwidth CNN Accelerator on FPGA Using Winograd and Block Floating Point Arithmetic

- Citation key: `wong2021bfpwinograd`.
- Authors: Yuk Wong; Zhenjiang Dong; Wei Zhang.
- Publication: ISVLSI 2021, pages 218–223; DOI 10.1109/ISVLSI51109.2021.00048.
- Source: [institutional publication record](https://researchportal.hkust.edu.hk/en/publications/low-bitwidth-cnn-accelerator-on-fpga-using-winograd-and-block-flo/).
- Related source: [Wong's 2021 thesis abstract](https://researchportal.hkust.edu.hk/en/studentTheses/a-low-bitwidth-cnn-accelerator-on-fpga-using-winograd-and-block-f/), DOI 10.14711/thesis-991012980220303412.
- Reviewed: 2026-12-05. Status: **Conference institutional abstract/metadata; related thesis full-text focused reading, Sections4.1–4.6 and opening5.1. Figure4.2 visually inspected.**
- Access: [full related thesis](https://repository.hkust.edu.hk/ir/bitstream/1783.1-115240/1/991012980220303412.pdf) obtained; conference full text remains unread.

## Findings and relevance

The conference abstract reports an FPGA CNN accelerator combining 10-bit block
floating point with Winograd. The related thesis abstract explicitly describes
integer arithmetic for Winograd encoding and channel accumulation within BFP
blocks. Thus a shared-exponent integer transform plus block accumulation is
already an architectural research direction.

## Comparison boundary

These abstracts do not specify whether spatial source cells are stored once
and reused across independently aligned overlapping windows, nor the scale
reconciliation schedule. That absence from an abstract cannot establish a gap
in the full work. Source-grid layout, live scale selection, working widths,
buffer reads and actual packing remain full-text comparison requirements.

The FPGA resource/quality claims were not reproduced. No energy ratio or
controller advantage is inferred from the abstract. The thesis and conference
paper are related evidence, not two independent demonstrations of the same
headline result.

## Thesis mechanism refresh,2026-12-05

The thesis chooses a shared exponent over a4×4 spatial tile and channel block;
Figure4.2 shows16 channels. Integer additions then implement the input transform.
Its architecture includes circular line storage, double-buffered input/output
tiles, reusable kernel storage, BFP processing elements and FP32 accumulation.
Section5.1 explicitly evaluates pretrained networks without retraining or added
calibration. Thus calibration-free BFP plus integer Winograd is already hardware
comparison territory.

The examined design reads FP16/FXP8 inputs before transformation. These sections
do not by themselves establish reuse of independently scaled producer-pixel codes
across overlapping consumers. Compare that ownership boundary, scale alignment,
working-width growth and actual buffer/packing costs. This thesis reading does
not upgrade access to the related conference paper or reproduce its results.
