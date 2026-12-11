# The Space Complexity of Approximating the Frequency Moments

- Citation key: `alon1999frequencymoments`.
- Authors: Noga Alon; Yossi Matias; Mario Szegedy.
- Publication: Journal of Computer and System Sciences 58(1), 137–147, 1999; preliminary STOC version 1996.
- Sources: [author manuscript](https://theory.stanford.edu/~matias/papers/ams_jcss.pdf); [publisher record](https://www.sciencedirect.com/science/article/pii/S0022000097915452).
- Reviewed: 2026-12-11. Focused author-manuscript Section 2.2 sign-counter/moment argument; extracted numerical glyphs are damaged. Screenshot requests produced no visible images. Lower-bound sections and complete proof audit remain unread; experiments not reproduced.

## Mechanism and comparison boundary

Maintains random signed linear counters and squares them to estimate the
second frequency moment. Four-wise independence controls the variance;
averaging and medians amplify confidence. Randomized low-state norm
observation is therefore classical.

For numerical activation vectors, real-valued updates, finite arithmetic and
confidence construction require explicit treatment. A probabilistic estimate
is different from a deterministic orthogonal-projection lower bound. Reusing
feedback-dependent sketches needs additional analysis; a finite candidate
family fixed before fresh randomness has a different scope. Counter count,
sign generation and per-value updates are hardware costs, not free scalars.
