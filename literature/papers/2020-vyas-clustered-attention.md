# Fast Transformers with Clustered Attention

- Citation key: `vyas2020clusteredattention`.
- Authors: Apoorv Vyas; Angelos Katharopoulos; François Fleuret.
- Publication: NeurIPS2020; arXiv2007.04825v2 metadata checked.
- Source: [proceedings PDF](https://proceedings.neurips.cc/paper_files/paper/2020/file/f6a8dd1c954c8506aadc764cc32b895e-Paper.pdf).
- Reviewed13December2026: Sections3.2–3.3, Proposition1/proof and clustering-cost discussion. Experiments/code not reproduced.

## Existing mechanism and boundary

Already groups nearby queries, computes attention for centroids, and refines
selected keys per query. Proposition1 bounds attention-distribution differences
using query distance and the key spectral norm. Clustering, projection and
refinement costs are explicit.

Query similarity, attention reuse and a Lipschitz justification are therefore
established prior. A new contribution needs a stronger scientific result than
adding a generic distance threshold. The inspected real-arithmetic bound does
not itself certify BF16 rounding, quantizer branches, hardware resource ordering
or final-task quality. A cheap valid bound, its observation timing and the
actual compared implementation remain separate obligations.
