# When Does Non-Negative Matrix Factorization Give a Correct Decomposition into Parts?

- Citation key: `donoho2003nmf`.
- Publication: NeurIPS2003.
- Source: [primary text](https://papers.neurips.cc/paper_files/paper/2003/file/1843e35d41ccf6e63273495ba42df3c1-Paper.pdf).
- Focused review,13December2026: Sections2–3 and simplicial-cone definition; uniqueness proofs and experiments not audited.

## Existing mechanism and comparison boundary

Interprets nonnegative factorization as containing observed vectors in a
simplicial cone inside the positive orthant. Nonnegativity alone does not ensure
a unique representation; additional source geometry matters.

This is mathematical prior for comparing positive and signed numerical
response dictionaries. A minimum-state cone argument or ray count is not a new
general factorization apparatus. Numerical rounding, preparation sparsity,
adaptive extra states and physical storage/service require separate proofs;
uniqueness conditions for image-part recovery cannot be transferred to those
questions merely by analogy.
