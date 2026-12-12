# Deep Reuse: Streamline CNN Inference On the Fly via Coarse-Grained Computation Reuse

- Citation key: `ning2019deepreuse`.
- Authors: Lin Ning; Xipeng Shen.
- Version: ICS2019, author draft.
- Source: [primary paper](https://research.csc.ncsu.edu/picture/publications/papers/ics19.pdf).
- Reviewed: 2026-12-12.

Focused primary reading: indexed author-PDF Sections3.1–3.3/Figures4–5/Algorithm1. Direct retrieval currently redirects to the author homepage; a full-paper audit and implementation reproduction were not completed. The draft carries a placeholder DOI, which is deliberately omitted.

## Mechanism and comparison boundary

Similar activation vectors are clustered online; centroid products replace repeated products. Sub-vector clustering combines partial outputs. LSH supplies cluster identifiers and permits reuse across batches. Similarity discovery, centroid work and result retrieval are paid runtime operations; the paper explicitly compares hashing cost with saved multiplication work.

Thus live input-dependent product reuse, including past-batch outputs, is established prior. It is not automatically a calibrated offline algorithm. For a residual-correction experiment, compare against this reuse mechanism and against current-vector rescaling. Generic cached linear products do not establish novelty. A proposed correction additionally needs its actual key/value relation, finite backend defect, readiness and total cost checked. This focused reading does not establish that every bounded-error dictionary policy is covered or absent.
