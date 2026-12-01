# Floating-Point Arithmetic on Round-to-Nearest Representations

- Citation key: `kornerup2012rn`.
- Authors: Peter Kornerup; Jean-Michel Muller; Adrien Panhaleux.
- Version: arXiv:1201.3914v1, submitted 2012-01-18; preprint.
- Source: [primary paper](https://arxiv.org/abs/1201.3914).
- Reviewed: 2026-12-01; focused full-text reading, Sections 2–3.

## Mechanism and comparison boundary

Binary RN-representations permit nearest rounding by truncating a signed-digit
sequence. The canonical encoding uses two's-complement bits plus an appended
round bit. An interval interpretation retains information about discarded
digits; subsequent sections develop arithmetic operations.

Section 2 explicitly distinguishes its tie rule from IEEE ties-to-even.
Consequently, an appended bit is established numerical-representation prior
art, but its existence does not prove that a proposed codec reproduces every
independent IEEE-style quantization grid. State the rounding rule, interval
semantics, initial clipping and allowed future precision changes explicitly.
This paper provides an arithmetic foundation, not a neural-network quality,
buffer-bandwidth or accelerator-energy measurement.
