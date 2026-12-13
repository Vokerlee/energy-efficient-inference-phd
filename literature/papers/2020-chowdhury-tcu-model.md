# A Computational Model for Tensor Core Units

- Citation key: `chowdhury2020tcumodel`.
- Rezaul Chowdhury; Francesco Silvestri; Flavio Vella.
- Pinned [arXiv:1908.06649v2](https://arxiv.org/abs/1908.06649v2),
  9 July 2020; [primary text](https://arxiv.org/html/1908.06649v2).
- Reviewed 13 December 2026: introduction, Section 3 model/discussion,
  Section 5/Theorem 12 and proof, Section 6. Other algorithm proofs and
  experiments were not validated. The later *Algorithm Design for Tensor
  Units* version was identified, but its full text was inaccessible here;
  its differences have not been audited.

## Existing interface-relative algorithmic apparatus

A RAM model augmented with native small-matrix multiplication separates scalar
operations, matrix-call latency and tall-LHS reuse. It explicitly assumes no
CPU/memory/unit concurrency. A simulation reduction transfers external-memory
lower bounds to a weak square-call TCU model, with specified memory/block size;
a separate condition relates weak and tall-call variants.

Thus an abstract native-matrix interface and its link to I/O complexity are
established. Word operations and asymptotic call costs do not supply cycle or
energy predictions for a particular chip. The pinned model excludes limited
numerical precision; its discussion of extensions is a historical research
question, not evidence that such extensions remain absent in 2026. A proposed
native-precision model needs a substantive result beyond adding width fields.
No current NVIDIA microarchitecture claim is adopted from its background.
