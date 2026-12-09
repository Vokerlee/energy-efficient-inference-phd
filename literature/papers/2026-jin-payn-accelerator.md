# Precision As You Need: A Stochastic-Computing Mixture-of-Precision Neural Network Accelerator

- Citation key: `jin2026paynaccelerator`.
- Authors: Haoran Jin; Barry Lyu; Kangqi Zhang; Jirong Yang; Soren Walther; Jonathan Postelnik; Qiuyi Ding; Justin Shin; Cheng Chiu; Aaron Xiong; Nathan Bleier.
- Version: arXiv:2612.12358v1, 8 December 2026.
- Source: [primary text](https://arxiv.org/html/2612.12358v1).
- Reviewed: 2026-12-09. **Focused primary reading**, §§III-B–III-E, IV-C–IV-G and V-A. RTL and kernels not inspected or reproduced.

## Mechanism and limits

Offline calibration prepares the policy; live operands select stream lengths.
Conversion, pipeline state and accumulation motivate the array organization.
Thermometer encoding preserves the conditional-generator product. Repacking
addresses length imbalance with explicit staging and indices.

Matched Sobol sequences and scrambling are used in software and RTL, so iid
Bernoulli variance laws cannot be assumed. Equation 11's activation count also
prevents treating arbitrary prefix truncation as another encoding length.

This hardware paper differs from the [September quantizer paper](2026-jin-stochastic-adaptive-quantizer.md).
Its calibrated dispatch does not establish calibration-free error guarantees.
