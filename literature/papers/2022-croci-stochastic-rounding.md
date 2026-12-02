# Stochastic rounding: implementation, error analysis and applications

- Citation key: `croci2022stochasticrounding`.
- Authors: Matteo Croci; Massimiliano Fasi; Nicholas J. Higham; Theo Mary; Mantas Mikaitis.
- Publication: Royal Society Open Science9(3),211631 (2022), DOI10.1098/rsos.211631.
- Sources: [published text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8905452/); [author-institution manuscript](https://eprints.maths.manchester.ac.uk/2843/1/cfhm22.pdf).
- Reviewed: 2026-12-02. **Full-text focused reading**, definition/Section2 and Sections6–7 of the January18,2022 manuscript; published metadata checked separately.

## Result and relevance

Surveys established stochastic rounding, probabilistic arithmetic-error analysis, and software/hardware realizations. Conditional centering supports high-probability bounds under stated assumptions; nearest rounding need not satisfy them. Stochastic rounding is not universally more accurate.

Implementation covers adding random bits before truncation, finite random precision, edge cases and hardware examples. Fewer random bits can lower hardware cost while weakening the intended probability contract.

## Transfer boundary

The survey does not provide an autonomous activation-width policy or an arbitrary network's task-quality guarantee. Operand rounding and arithmetic accumulation are distinct. A deterministic reused bit stream cannot simply inherit ideal independent-rounding assumptions. RNG cost, finite-resolution bias and actual output stores need separate accounting. No implementation was reproduced.
