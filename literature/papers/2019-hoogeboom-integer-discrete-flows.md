# Integer Discrete Flows and Lossless Compression

- Citation key: `hoogeboom2019integerflows`.
- Emiel Hoogeboom, Jorn Peters, Rianne van den Berg, Max Welling.
  Advances in Neural Information Processing Systems 32, 2019.
- [Proceedings and metadata](https://papers.nips.cc/paper/2019/hash/9e9a30b74c49d07d8150c8c83b1ccf07-Abstract.html),
  [primary text](https://arxiv.org/html/1905.07376).
- Focused reading, 15 December 2026: Section 3 opening and Section 3.1,
  arXiv v4. Appendix constructions, code and experiments unaudited.

## Existing apparatus and transfer boundary

Integer additive coupling keeps one partition unchanged and translates the
other by a rounded prediction. This constructs bijective integer layers and
avoids information loss from quantizing a continuous inverse.

Choosing a reversible numerical representation is therefore established.
It does not make an arbitrary BF16-to-FP32 matrix program invertible: overflow,
rounding, operand legality, inverse computation and storage lifetime require
separate guards. No hardware gain or lossless finite-width implementation
was independently validated here.
