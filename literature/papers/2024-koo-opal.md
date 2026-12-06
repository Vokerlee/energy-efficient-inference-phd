# OPAL: Outlier-Preserved Microscaling Quantization Accelerator for Generative Large Language Models

- Citation key: `koo2024opal`.
- Authors: Jahyun Koo; Dahoon Park; Sangwoo Jung; Jaeha Kung.
- Source: [primary text](https://arxiv.org/html/2409.05902v1).
- Reading: arXiv2409.05902v1,6 September2024; focused primary reading §§3–5 on2026-12-07; unreproduced.

## Mechanism and comparison boundary

Live activation blocks preserve four BF16 outliers and shift-quantize the remainder. FP outlier lanes and INT lanes merge their results. OWQ weights and layer-position-dependent bit choices remain preparation decisions.

This establishes hardware activation quantization with outlier routing, beyond a software proposal. Compare detection, mixed-type weight delivery, scale state and separate execution paths. Reported efficiency uses RTL synthesis and modeled SRAM, not measured silicon or our memory/queue contract.
