# Is Finer Better? The Limits of Microscaling Formats in Large Language Models

- Citation key: `fasoli2026microscaling`.
- Authors: Fasoli, Andrea; Kar, Monodeep; Liu, Chi-Chun; Venkataramani, Swagath; Srinivasan, Viji; Chang, Leland; Wang, Naigang.
- Publication: ICLR 2026; the initial review used the preprint.
- Source: [paper](https://arxiv.org/abs/2601.19026v1); [full text reviewed](https://arxiv.org/pdf/2601.19026v1).
- Reviewed: 2026-11-08. Status: **full-text focused reading**.
- Reading focus: Small-block anomaly, scale dynamic range, and analytical explanation.
- Evidence: Numerical analysis and LLM distribution/model experiments.

## What it establishes

Shows conditions where smaller quantization blocks worsen results because the scale representation itself has insufficient range.

## Relevance to our goals

Requires testing scale encoding rather than assuming finer groups always improve activation quantization.

## Limits and transfer conditions

The phenomenon depends on specific formats and distributions. It is not a universal failure of fine-grained quantization or measured energy evidence.

## Primary refresh: pointwise versus distributional claims

On 13 December 2026, Sections 2.1 and 3.1 were reread in the primary v1 PDF.
The scale formula leaves the scale quantizer and normalization constant explicit.
The text describes smaller-block improvement as typical rather than strict.
Its scale-range anomaly must not be conflated with a universal pointwise
restriction theorem. Our sufficient argument for range-covering, unclipped,
nested binary grids has stronger premises; it does not apply to arbitrary
floating scale encodings or calibrated clipping rules. No additional source
proof or numerical experiment was reproduced during this refresh.

## Conference-version refresh, 15 December 2026

[Conference primary PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/97ca7168c2c333df5ea61ece3b3276e1-Paper-Conference.pdf).
Focused Sections 3.1, equations (3)–(4), and Appendix F.3–F.4; no numerical
reproduction. The analysis conditions distributional MSE on the block maximum
and accounts for error introduced by quantized scales, including zero scales.
It is a different claim from a deterministic all-source relative-error
envelope. The earlier v1 reading remains a version-specific record.
