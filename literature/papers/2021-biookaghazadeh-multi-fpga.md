# Toward Multi-FPGA Acceleration of the Neural Networks

- Citation key: `biookaghazadeh2021multifpga`.
- Authors: Saman Biookaghazadeh; Pravin Kumar Ravi; Ming Zhao.
- Publication: ACM JETC17(2),article25,2021; DOI10.1145/3432816.
- Source: [author PDF](https://visa.lab.asu.edu/web/wp-content/uploads/2015/11/JETC2021.pdf).
- Reviewed: 2026-11-30. Status: **full-text focused reading**, Sections2.2,3.1–3.2.

## Findings and relevance

Uses Winograd processing within a semi-1D FPGA pipeline supporting2D/3D
convolutions. Frame-major versus output-channel-major scheduling changes
reuse and memory traffic. Oversized3D weights are split into child layers,
with partial outputs accumulated by the writer. Prepared weights, local
caching and actual distribution order are part of the architecture.

## Limits

This is not evidence that every convolution uses a full three-axis transform.
C3D/VGG measurements and external-memory/multi-FPGA links differ from modern
video VAEs and an on-chip-memory accelerator. Reported performance is not
reproduced; no current-group quantization or new accuracy contract is inferred.
