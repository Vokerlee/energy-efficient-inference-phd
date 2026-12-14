# Selecting an interval integer with maximum trailing zero bits

- Citation key: `stackoverflow2011intervalzeros`.
- Contributors: question by `0__`; answers by Rex Kerr, Daniel C. Sobral, John and `0__`.
- Type: primary public algorithm discussion, 2011-05-27; not a peer-reviewed paper.
- Primary: [question and answers](https://stackoverflow.com/questions/6156502/integer-in-an-interval-with-maximized-number-of-trailing-zero-bits).
- Reviewed: 2026-12-14, question and four answers. Code and timing claims were not reproduced.

## Prior and comparison boundary

The discussion explicitly asks for the unique positive integer in a closed
interval with the most trailing binary zeros. Answers use masking, bit search
and binary splitting. Thus selecting the coarsest dyadic representative inside
an allowed interval is an established computational problem.

This source is evidence of prior public discussion, not a proof of every
closed-form implementation or a numerical-accuracy theorem. It does not derive
BF16-specific intermediate widths, recover tolerance-qualified precision
predicates, describe a native FP8 carrier, or price hardware observation.
Those statements need their own proofs. Fixed machine-word work also does not
establish a one-cycle implementation or total energy saving.
