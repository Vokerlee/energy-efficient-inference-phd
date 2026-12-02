# Quantized Winograd Convolution

- Citation key: `pan2026quantizedwinogradpatent`.
- Inventors: Shuokai Pan; Gerti Tuzi; Dibakar Gope.
- Publication: US20260134055, application18/989,496; published2026-05-14.
- Source: [reproduced original patent disclosure](https://patents.justia.com/patent/20260134055).
- Reviewed:2026-12-02. Full-text focused reading of Quantization and Challenges, Training of Scale Matrices, and Hardware and Inference. Google Patents was inaccessible; formulas in the HTML transcription were not independently checked against page images.

## Mechanism and comparison boundary

Combines group-wise quantized Winograd with learned diagonal transform scales.
Scale preparation uses random noise or calibration inputs; the disclosure also
allows one learned set shared across layers. Activation quantization itself uses
current forward-pass min/max, so describing the entire method as offline would
be incorrect.

Explicitly chooses transform dimensions and quantization groups to match integer
SIMD widths, discusses32-bit integer products, and allows floating-point execution
for small layers. This is relevant prior art for jointly selecting convolution
arithmetic, integer conversion and hardware-compatible dimensions.

Learned transform scales, live activation scales and execution layout are distinct
mechanisms. The inspected sections do not measure our K128/K256,N128 pipeline,
its output-bank constraints or bit-level equality to a fixed encoded direct path.
Compare those concrete contracts rather than claiming novelty for runtime
quantization or ISA alignment alone. No implementation was reproduced and no
legal assessment is made.
