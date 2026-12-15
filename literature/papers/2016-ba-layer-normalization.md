# Layer Normalization

- Citation key: `ba2016layernormalization`.
- Authors: Jimmy Lei Ba; Jamie Ryan Kiros; Geoffrey E. Hinton.
- Version: arXiv 1607.06450v1, 21 July 2016.
- Source: [primary text](https://arxiv.org/html/1607.06450v1).
- Reviewed: 2026-12-15. **Focused primary reading:** Section 3/equations 3–4 and Section 5.1 opening/equation 5/Table 1. Later geometry, experiments and implementations were not audited or reproduced.

## Relevant established definition

Layer statistics are computed within a training case; learned per-coordinate gain and bias follow normalization. The paper also discusses weight/data invariances. This supplies the producer definition, rather than a new normalization mechanism.

## Transfer boundary

The real-valued equations do not specify a native reduction tree, stabilization constant, square-root implementation or output cast. Finite BF16 outputs need not have exactly unit variance, and learned affine parameters can change their mean. A precision-control argument must declare its actual producer and encoder; an ideal normalization invariant alone does not establish a constraint on quantization residuals. No native fixed-point behavior or trained-network reachability is inferred from this source.
