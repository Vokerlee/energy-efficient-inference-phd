# Wino Vidi Vici: Conquering Numerical Instability of 8-Bit Winograd Convolution for Accurate Inference Acceleration on Edge

- Citation key: `mori2024wino`.
- Authors: Pierpaolo Mori; Lukas Frickenstein; Shambhavi Balamuthu Sampath; Moritz Thoma; Nael Fasfous; Manoj Rohit Vemparala; Alexander Frickenstein; Christian Unger; Walter Stechele; Daniel Mueller-Gritschneder; Claudio Passerone.
- Publication: WACV 2024.
- Sources: [publisher record](https://openaccess.thecvf.com/content/WACV2024/html/Mori_Wino_Vidi_Vici_Conquering_Numerical_Instability_of_8-Bit_Winograd_Convolution_WACV_2024_paper.html); [institutional accepted manuscript with supplement](https://iris.polito.it/retrieve/handle/11583/2987510/702514).
- Reviewed: 2026-11-24; refreshed 2026-12-08. **Full-text focused reading:** Sections 3.2–3.4 and Supplement S1.B/S2 through the institutional manuscript. Direct publisher retrieval remains blocked.

## Mechanism and relevance

Combines Winograd-aware training, learned clipping and complex F4. Transformed
activation/weight thresholds are initialized from warm-up distributions and
updated by gradient descent. Real and imaginary components share clipping
factors. This is training-time adjustment, distinct from observing each current
inference block without activation calibration.

Supplement S2 explicitly exploits conjugate symmetry: sixteen real entries and
ten complex pairs need thirty-six real component values. Three-product complex
multiplication gives forty-six real products. Conjugate packing and shared
complex clipping are therefore established comparison baselines.

## Comparison boundary

The stated low-bit intermediates do not by themselves specify our per-K
FP32-add/16-bit-store recurrence, complete state lifetimes or codec placement.
The inspected sections do not supply a bank/port schedule or measured costs for
our fixed-width matrix interface. MAC reductions are not whole-chip energy.

A common real/imaginary scale alone does not guarantee their integer sum fits
INT8; headroom and code-sum consistency require an explicit implementation
check. This mathematical boundary is not a claim that the paper lacks every
possible remedy or that a generic remedy would be novel.
