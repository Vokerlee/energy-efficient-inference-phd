# Suppression of parasitic oscillations due to overflow and quantization in recursive digital filters

- Citation key: `werter1989filters`.
- M. J. Werter. PhD thesis, Technische Universiteit Eindhoven, 1989.
- [Institutional version](https://pure.tue.nl/ws/files/3617586/297034.pdf);
  [DOI](https://doi.org/10.6100/IR297034).
- Focused reading, 14 December 2026: metadata, Section 3.2, printed pp. 68–75;
  not a full-thesis reading, proof-dependency audit or implementation reproduction.

## Classical finite-word dynamics and the scope of transfer

First-order recursive filters already exhibit persistent states and periodic
behavior caused by finite-word rounding. The section separates rounding and
truncation, zero input and forced periodic input, with explicit coefficient
and quantizer assumptions.

This is substantive prior for controller deadbands. A real contraction is
insufficient evidence that two rounded histories forget their differences.
Its rounding convention cannot silently supply nearest-even tie behavior.
The inspected section does not provide our priced simulation procedure;
that observation is a reading-scope statement, not an absence or novelty proof.
