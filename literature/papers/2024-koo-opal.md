# OPAL: Outlier-Preserved Microscaling Quantization Accelerator for Generative Large Language Models

- Citation key: `koo2024opal`.
- Authors: Jahyun Koo; Dahoon Park; Sangwoo Jung; Jaeha Kung.
- Source: [primary text](https://arxiv.org/html/2409.05902v1).
- Reading: arXiv2409.05902v1,6 September2024; focused primary reading §§3–5 on2026-12-07; §§3.1–3.2 and4.3 refreshed the same day; unreproduced.

## Mechanism and comparison boundary

Live activation blocks preserve four BF16 outliers and shift-quantize the remainder. FP outlier lanes and INT lanes merge their results. OWQ weights and layer-position-dependent bit choices remain preparation decisions.

This establishes hardware activation quantization with outlier routing, beyond a software proposal. Compare detection, mixed-type weight delivery, scale state and separate execution paths. Reported efficiency uses RTL synthesis and modeled SRAM, not measured silicon or our memory/queue contract.

## Selection before conversion and packet-cost boundary

Section3.1 chooses the shared exponent after preserving the largest outliers,
using the next ranked exponent; Section4.3 routes outliers and aligned weights
to the floating-point units. Selection before inlier conversion and rank-based
scale control are therefore prior mechanisms, not a new effect of our observer.

Equation1 counts value payload and shared-scale bits. It does not by itself
price an explicit per-row index packet, bank alignment, source retention or
selection throughput for our interface. Do not copy that ratio as total target
storage or assume128 values are selected in one clock. Its BF16 exception path
also differs from exact bounded integer HIGH repair.
