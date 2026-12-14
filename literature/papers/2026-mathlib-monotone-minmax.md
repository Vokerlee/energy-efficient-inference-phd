# Mathlib: monotone maps preserve minimum and maximum

- Citation key: `mathlib2026minmax`.
- Authors: Mathlib contributors; source file credits Mario Carneiro.
- Primary source: [pinned Order/MinMax.lean](https://github.com/leanprover-community/mathlib4/blob/bcc06535f883616dc5bbe0d6717b96c876d316f6/Mathlib/Order/MinMax.lean).
- Commit: `bcc06535f883616dc5bbe0d6717b96c876d316f6`; blob: `940b56cf0ec7b481c9c49c7d15b5e62e962a71ea`.
- Focused source reading, 2026-12-14: `Monotone.map_max`, the dual declaration and neighboring order assumptions. No Lean execution or new proof mechanization.

## Established foundation

A nondecreasing function between linear orders commutes with minimum and
maximum. This elementary order-algebra foundation already exists; neither a
lattice-homomorphism framework nor generic monotone quantized pooling is new.

## Transfer boundary

A numerical application still needs to prove its particular encoder monotone,
state its source/budget domain, and specify the full observed interface.
Preserving an approximate maximum value does not establish preservation of
original argmax indices, derivative masks or source-error certificates.
The inspected Lean declarations do not verify our quantizer or hardware.
