# Achieving high precision in analog in-memory computing systems

- Citation key: `mannocci2026aimcprecision`.
- Authors: Piergiulio Mannocci; Giacomo Larelli; Marco Bonomi; Daniele Ielmini.
- Publication: npj Unconventional Computing3, article1, 2026-01-07; DOI10.1038/s44335-025-00044-2.
- Source: [publisher](https://www.nature.com/articles/s44335-025-00044-2); [full PDF](https://www.nature.com/articles/s44335-025-00044-2.pdf).
- Reviewed: 2026-12-07. Status: **primary full-text focused reading**.
- Reading focus: Error sources in AIMC systems; Analog and bit slicing; equations3,5–9 and Figure3.
- Evidence: Review of implementations/models, not a new target-device measurement.

## Mechanism and relevance

Separates matrix programming, input/DAC and readout/ADC errors. Weighted slice
reconstruction magnifies slice errors; parallel slices require extra hardware,
while sequential slices add operations. Precision recovery is therefore coupled
to representation, converters and scheduling, not merely nominal input bits.

This is prior art for examining error amplification in LOW/HIGH decompositions.
An exact digital integer/F32 merge proof does not establish exact analog dots.

## Comparison boundary

The resistive-AIMC examples do not characterize our systolic or optional photonic
backend. Preserve slice-error correlations, deterministic offsets and operating
ranges rather than importing a generic independent Gaussian model or a reported
noise coefficient. Digital sparse correction is also paid work; compare it with
fully digital HIGH processing as a strong alternative. No hardware, noise model
or neural-quality result was reproduced. The review does not establish a new
runtime activation selector or an energy benefit for our proposed format.
