# Quantization

- Citation key: `gray1998quantization`.
- Authors: Robert M. Gray; David L. Neuhoff.
- IEEE Transactions on Information Theory 44(6), 2325–2383, 1998.
- DOI: [10.1109/18.720541](https://doi.org/10.1109/18.720541).
- [Published article hosted at the University of Michigan](https://www.eecs.umich.edu/courses/eecs651/w05/quantization.pdf).
- Focused primary reading, 15 December 2026: “D. Universal Quantization”, printed pages 2370–2371. Other sections and the original referenced proofs were not audited.

## Existing apparatus and research relevance

The review describes established multiple-codebook coding for composite and
nonergodic sources, including selection metadata and the tradeoff between
distortion, coding rate and complexity. Selecting a codebook for local source
behavior therefore has a long history; a latent regime or a selector bit is
not a new general principle.

This is a useful adjacent-field baseline when interpreting modern adaptive
activation formats. A statement proved for i.i.d. block coordinates should
retain that premise when transferred to grouped, correlated tensor data.
Conversely, correlation alone does not establish an advantage: the competing
loss profiles and available information must be examined.

The coding analysis does not provide an inexpensive accelerator observer or
native matrix instruction. Decoding, acquisition, operand retention, selector
traffic and finite arithmetic need separate contracts. No experiments or
hardware performance were reproduced in this reading.
