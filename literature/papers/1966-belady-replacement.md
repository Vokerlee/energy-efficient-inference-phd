# A study of replacement algorithms for a virtual-storage computer

- Citation key: `belady1966replacement`.
- Author: L. A. Bélády.
- Publication: IBM Systems Journal 5(2), 78–101, 1966.
- Source: [original paper scan](https://users.informatik.uni-halle.de/~hinnebur/Lehre/Web_DBIIb/uebung3_belady_opt_buffer.pdf).
- Reviewed: 2026-12-04. Status: **full-text focused reading**.
- Reading focus: Optimal replacement and MIN sections; comparison with history-based policies.

## Mechanism and relevance

The paper distinguishes practical history-based replacement from a theoretical
optimum using the subsequent reference sequence. MIN supplies a comparison
baseline for system studies.

For fixed matrix loops, future RHS-group references can be determined from
the program rather than activation values. A future-reference cache bound
can therefore reveal weaknesses in a permanent-pin or LRU baseline. This
is established replacement theory, not a new inference algorithm.

## Limits and transfer conditions

Equal-size demand-fetch blocks, available capacity and a specified reference
sequence define the comparison. A minimum-miss result does not optimize
latency, prefetch overlap, bank conflicts, unequal transfer costs or energy.
It also does not establish hardware support for the assumed replacement
choices. Accumulator storage, input workspace and scale metadata require
separate capacity and traffic accounting.
