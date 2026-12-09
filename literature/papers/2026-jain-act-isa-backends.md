# Automatically Generating ML Compiler Backends from Tensor Accelerator ISA Descriptions

- Citation key: `jain2026act`.
- Authors: Devansh Jain; Akash Pardeshi; Marco Frigo; Kaustubh Khulbe; Krut Patel; Saatvik Lochan; Jai Arora; Charith Mendis.
- Publication/version: PACMPL 10 (OOPSLA2), Article 325, 2026; DOI 10.1145/3839457; reviewed arXiv:2510.09932v2, 2026-08-18.
- Source: [primary text](https://arxiv.org/html/2510.09932v2).
- Reviewed: 2026-12-09. Focused primary reading: Sections 2.4, 4–5 overview, 7 and 8.5–8.6; complete generated backend not audited.

## Mechanism and comparison boundary

ACT derives accelerator backends from TAIDL ISA descriptions. Its
instruction-selection path uses conditional tensor rewrites and equality
saturation; later stages allocate memory, schedule and emit assembly.
Candidate enumeration is separate from cost-model selection and can use
analytical, learned or simulator-based models.

Generating candidates from an ISA and evaluating their costs is already a
substantial existing approach. A proposed optimization-search contribution must
identify a specific additional mechanism, correctness condition and useful
result. Generic compiler construction is insufficient. Reported Gemmini RTL
results and CPU/GPU timings retain their respective measurement domains; they
do not establish another chip's energy. Results were not reproduced.
