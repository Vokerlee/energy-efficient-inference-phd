# VC-Attention: Value Smoothing and Softmax Casting for Low-bit Attention

- Citation key: `li2026vcattention`.
- Authors: Xingyang Li; Dongyun Zou; Shining Zhang; Jiacheng Chen; Haocheng Xi; Lvmin Zhang; Jun-Yan Zhu; Song Han; Zhekai Zhang; Yujun Lin; Muyang Li.
- Version: arXiv2609.15810v2,30 November2026; preprint.
- Source: [primary text](https://arxiv.org/html/2609.15810v2).
- Reviewed: 2026-12-09; Sections3.1–3.3 and AppendixB, with denominator discussion in AppendixC. No reproduction or complete proof audit.

## Mechanism and comparison boundary

Online clustering groups similar value tokens; key/value permutation preserves
unmasked attention. Block means are removed before value quantization and
restored using row masses. ExpCast approximates probability codes directly
from scores. Normalizing by the quantized probability sum is a crucial control
against ordinary low-bit attention, not a new improvement to claim separately.

Clustering and gathering are paid preprocessing. The deployed schedule uses
smoothing early in denoising and periodically reuses permutations. Causal masks
limit legal permutations; the evaluated head dimension is128.

This establishes strong online, training-free video-attention mechanisms.
Reported GPU gains are not target-chip energy. Its value-error attribution
depends on the tested format and baselines; it does not prove values dominate
every quantized attention implementation or certify arbitrary feedback control.

## Focused stored-mass revisit,13December2026

Section3.2 Equation6 uses the sum of quantized weights for both mean restoration
and denominator updates, with the same online rescaling. AppendixC PropositionC.1
conditions its diameter/variation bound on consistent normalization and positive
relative weight bounds. The constant-value test in that appendix diagnoses
row-scale mismatch. Thus mean restoration, denominator matching and their
output geometry are explicit prior; native accumulation error and paid live
certificate acquisition remain separate obligations.
