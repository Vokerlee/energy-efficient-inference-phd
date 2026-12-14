# One Polynomial Approximation to Produce Correctly Rounded Results of an Elementary Function for Multiple Representations and Rounding Modes

- Citation key: `lim2022rlibmall`.
- Authors: Jay P. Lim; Santosh Nagarakatte.
- PACMPL 6, POPL, Article 3, 2022; [DOI10.1145/3498664](https://doi.org/10.1145/3498664).
- [Author paper](https://people.cs.rutgers.edu/~sn349/papers/rlibmall-popl-2022.pdf);
  [extended text](https://arxiv.org/html/2108.06756v2);
  [implementation](https://github.com/rutgers-apl/rlibm-all).
- Reviewed 14 December2026: publication metadata, introduction, Section4.1,
  Theorem1 and Section5.2/Theorem5 statement. Full proof and software unreproduced.

## Existing apparatus and comparison

A round-to-odd intermediate with two extra bits preserves subsequent rounding
across narrower precisions and five modes, under the same exponent-bit count.
Polynomial synthesis targets corresponding rounding intervals.

This establishes a strong prior for carriers preserving later numerical
observations. A comparison must distinguish exact rounded outputs from
fixed-tolerance finite-book feasibility. Different FP8 exponent layouts and
rescaling require their own premises; their difference alone is not novelty.
Live acquisition, exceptional information, addressability and complete operand
service still need a matched analysis. This reading establishes neither a
cheap hardware implementation nor priority for a restricted extension.
