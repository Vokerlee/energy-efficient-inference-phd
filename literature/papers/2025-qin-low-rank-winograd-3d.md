# Low-rank Winograd transformation for3D convolutional neural networks

- Citation key: `qin2025lowrankwinograd`.
- Authors: Ziran Qin; Mingbao Lin; Huabin Liu; John See; Gui Zou; Weiyao Lin.
- Publication: Science China Information Sciences68(5),159101:1–2,2025; DOI10.1007/s11432-023-4340-9.
- Primary sources: [letter](https://www.sciengine.com/doi/pdf/AA2360CDE00540D3B3224092CF7A8E78), [13-page supplement](https://files.sciengine.com/gridfs/1907677080485625856/edit_SCIS-2023-1388-supplementary.pdf), [earlier three-author preprint](https://arxiv.org/html/2301.11180v1).
- Reviewed:2026-12-04. Status: **focused reading** of indexed two-page letter text, supplementB–C andD-table notes, preprint§§3–4. Letter PDF direct retrieval failed; supplement PDF and preprint HTML were accessible. Final authors/version differ from2023preprint.

## Mechanism and comparison boundary

Fine-tunes low-rank updates to transformed3D weights, then learns a shared
coordinate-column mask. Retained coordinates select compatible weights,
activations and inverse-transform rows, permitting dense compact inference.
Sparsity follows training-time scoring and retraining; it is not live
input-dependent precision selection. The final work includes a mobile ARM
kernel. SupplementTableD1 reports arithmetic-reduction ratios separately
from implementation experiments.

This is direct prior art for combining3D Winograd, structured coordinate
sparsity and practical execution. Neither that combination nor compact
coordinate dispatch alone establishes novelty. Runtime selection without
retraining and hardware-efficient statistics require a distinct mechanism;
its absence is not established by this focused reading. Generative-decoder
fidelity, causal tails and fixed-K/output-port costs remain separate tests.
