# Method and system for convolution model multi-mode hardware accelerator

- Citation key: `zhang2020multimodeconv`.
- Inventors: Lei Zhang; Jun Qian.
- Publication: WO2020168423A1,2020-08-27.
- Source: [primary technical disclosure](https://patents.google.com/patent/WO2020168423A1/en).
- Reviewed: 2026-12-07. Focused primary reading, paragraphs0030–0032/0043–0047; not reproduced.

## Mechanism and comparison boundary

Select sparse direct convolution or Winograd using weight/input zero density.
Input counts can be collected while writing the preceding layer's output;
weights are known beforehand. Programmable thresholds or tables drive selection,
and modes may share multipliers. Thus producer-side statistics and selectable
convolution paths already have a hardware disclosure.

Its illustrative multiplication ratios are not complete timing or energy
measurements. It does not establish an autonomous precision/error controller,
bank-feasible tiled schedule or quality result for modern generative models.
The technical comparison requires those details; no legal interpretation is made.
