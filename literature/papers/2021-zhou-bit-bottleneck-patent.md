# Sparse quantization neural network coding mode identification method and system

- Citation key: `zhou2021bitbottleneck`.
- Inventors: 周喜川; 刘奎; 梁松红. Applicant: Chongqing University.
- Publication: WO2021174790A1, 10 September 2021; priority 5 March 2020.
- Source: [technical disclosure](https://patents.google.com/patent/WO2021174790A1/en).
- Reviewed: 2026-12-04. Status: **full-text focused reading** of translated description, deployment steps and claims 1–5. Patent disclosure, not a peer-reviewed experiment or legal-status assessment.

## Mechanism and relevance

The disclosure selects significant activation bits through a rate–distortion formulation and sparse coefficient optimization over training samples. Bit bottlenecks are trained before convolutions, followed by network tuning. Deployment loads learned weights, bit coefficients and biases. The described accelerator includes input rearrangement, buffers, convolution and bit-bottleneck processing.

## Transfer limits

This establishes prior disclosure of activation rate–distortion optimization combined with hardware integration. The inspected deployment sequence does not establish a fresh constrained mode search for every current source tile. It therefore neither validates that specific mechanism nor makes the generic combination new. No implementation measurements, novelty conclusion or freedom-to-operate conclusion are inferred here.
