# Dynamic Tensor Rematerialization

- Citation key: `kirisame2021dtr`.
- Marisa Kirisame, Steven Lyubomirsky, Altan Haan, Jennifer Brennan,
  Mike He, Jared Roesch, Tianqi Chen, Zachary Tatlock. ICLR 2021.
- [Primary text and metadata](https://arxiv.org/html/2006.09616), v4.
- Focused reading, 15 December 2026: Section 2 and Appendix C.1.
  Complete formal proofs, implementation and experiments unaudited.

## Existing apparatus and transfer boundary

An online runtime evicts tensors and replays producing operations on demand,
using dependency and cost metadata. Its operator model assumes pure functions;
the simulator distinguishes storage from tensor views.

Dynamic retention and replay are established. Native arithmetic, stateful
controllers and alternative recovery routes need explicit contracts; adding
them does not by itself establish a new scientific apparatus. No runtime or
target-energy result was reproduced.
