# Low Bitwidth CNN Accelerator on FPGA Using Winograd and Block Floating Point Arithmetic

- Citation key: `wong2021bfpwinograd`.
- Authors: Yuk Wong; Zhenjiang Dong; Wei Zhang.
- Publication: ISVLSI 2021, pages 218–223; DOI 10.1109/ISVLSI51109.2021.00048.
- Source: [institutional publication record](https://researchportal.hkust.edu.hk/en/publications/low-bitwidth-cnn-accelerator-on-fpga-using-winograd-and-block-flo/).
- Related source: [Wong's 2021 thesis abstract](https://researchportal.hkust.edu.hk/en/studentTheses/a-low-bitwidth-cnn-accelerator-on-fpga-using-winograd-and-block-f/), DOI 10.14711/thesis-991012980220303412.
- Reviewed: 2026-11-30. Status: **primary institutional abstracts/metadata only**.
- Access limitation: thesis DOI/repository redirects failed; conference full text was not obtained.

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
