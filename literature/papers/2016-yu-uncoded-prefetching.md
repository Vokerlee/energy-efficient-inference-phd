# The Exact Rate-Memory Tradeoff for Caching with Uncoded Prefetching

- Citation key `yu2016uncoded`.
- Qian Yu, Mohammad Ali Maddah-Ali and A. Salman Avestimehr. [Primary preprint](https://arxiv.org/abs/1609.07817), 2016.
- Reading scope. Definition 1, statement of the tradeoff and virtual decoder in the converse.

## Role

For fixed placement indices a virtual decoder can recover demanded files successively. It needs no new copy of a bit from an already decoded file. Averaging the resulting bounds over orders accounts for overlap. In [whole-vector replay](../../notes/core/when-normalization-forces-replay.tex) the virtual user can choose addresses using earlier returned data and a shared state. Simulating the reads as they occur permits two accounting bounds for the same trajectory, one for stored bits and one for the subset actually read.
