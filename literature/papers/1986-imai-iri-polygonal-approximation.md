# Computational-Geometric Methods for Polygonal Approximations of a Curve

- Citation key: `imai1986polygonalapproximation`.
- Authors: Hiroshi Imai; Masao Iri.
- Publication: Computer Vision, Graphics, and Image Processing36, 31–41, 1986.
- Text: [primary paper OCR mirror](https://www.academia.edu/15580019/Computational_geometric_methods_for_polygonal_approximations_of_a_curve).
- Companion: [secondary teaching demonstration](https://compgeo.github.io/iri-imai/dist/index.html).
- Reviewed: 2026-12-11. Focused reading of primary OCR Sections 2.1–2.2 and the companion's feasible-edge explanation. Original typeset PDF, remaining algorithms and complete proofs were not inspected; no implementation was run.

## Mechanism

The paper constructs an acyclic graph whose vertices are candidate retained
points. An arc is allowed when replacing the intervening subcurve satisfies
the stated error criterion. A minimum-edge path gives a minimum-segment
subsequence. Graph construction and path search have separate costs.

## Relevance and limits

Using a feasibility graph to minimize a table or retained approximation is
an established algorithmic pattern. A generic shortest-path reduction is not
a new scientific contribution merely because its vertices represent metadata.

The paper's geometric error criteria differ from multiplicative upper-envelope
error for quantization moments. Such a specialization needs its own edge test
and proof that adjacent retained elements determine feasibility. Rounded
coefficients can invalidate an exact-tangent argument. Optimality is relative
to the allowed approximation class; it does not establish optimal runtime
observers, hardware cost or neural accuracy. OCR uncertainties must not be
silently treated as verified typeset formulas.
