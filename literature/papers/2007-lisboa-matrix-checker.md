# A Low Cost Checker for Matrix Multiplication

- Citation key: `lisboa2007matrixchecker`.
- Authors: C. A. Lisbôa; M. I. Erigson; L. Carro.
- Venue/year: IEEE Latin-American Test Workshop, 2007, as also identified in Ji–Mascagni–Li's 2017 bibliography, reference 31.
- Source: [author-hosted six-page manuscript](https://www.inf.ufrgs.br/~calisboa/LATW2007A/LowCostCheckerMatrMultCamRdyRev.pdf).
- Reviewed: 2026-12-11. **Focused primary reading**, Sections 3.1–4.2 and Tables 1–3. No circuit or experiment reproduced; DOI not independently verified.

## Mechanism and relevance

Implements a hardware matrix-product checker based on Freivalds verification.
It uses a binary vector and its complement: an error affecting one result
element cannot be masked in both checks. The complement is dependent on the
first vector, not another independent trial. The stated guarantee is scoped
to the single-result-error setting.

The example uses combinational matrix/checker circuits with positive 8-bit
inputs and 20-bit outputs. Evaluation estimates gate counts and operation
counts and uses MATLAB fault injection. It is not a measured modern systolic
accelerator or energy benchmark. Its checker overhead is material in the
reported small matrix cases.

## Transfer boundary

Hardware randomized checking is therefore established prior art. A dense
quantization residual, relative Frobenius tolerance, numerical reference
arithmetic and early precision commitment need different contracts. Do not
infer general multi-element error detection from the complementary-vector
single-error theorem, or native tiled-array cost from full combinational area.

Prepared projections, checker storage, matrix/vector data movement and
adaptive reuse still need explicit prices. A new task or hardware mapping
alone does not establish a new checking algorithm. The figures were not
visually audited; no silicon implementation or replicated measurements are
claimed.
