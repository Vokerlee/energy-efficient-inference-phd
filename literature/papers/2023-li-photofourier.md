# PhotoFourier: A Photonic Joint Transform Correlator-Based Neural Network Accelerator

- Citation key: `li2023photofourier`.
- Authors: Shurui Li; Hangbo Yang; Chee Wei Wong; Volker J. Sorger; Puneet Gupta.
- Publication: HPCA2023,15–28; preprint arXiv2211.05276.
- Sources: [conference PDF](https://nanocad.ee.ucla.edu/wp-content/papercite-data/pdf/c122.pdf), [author metadata](https://shuruili.com/publication/photofourier).
- Reviewed: 2026-12-06. Focused reading: SectionsV-B/C/F, conversion power, temporal accumulation and dataflow.

## Mechanism and comparison

Photodetector charge accumulation precedes ADC readout, reducing repeated partial-sum conversions. Input broadcasting shares input-generation resources. The examined design chooses accumulation depth16 after accuracy/utilization analysis; deeper integration requires larger/slower detectors.

Accumulation before conversion and conversion-aware dataflow are established. Treating pre-ADC accumulation as full precision in the model does not prove noiseless physical arithmetic. Reported conversion-power shares are design-specific. A new live depth/precision selector would need saturation/noise bounds, causal statistics, receiver service and model-output validation; the general idea of reducing ADC events is insufficient novelty.
