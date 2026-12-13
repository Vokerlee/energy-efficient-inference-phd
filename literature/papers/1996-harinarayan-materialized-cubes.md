# Implementing Data Cubes Efficiently

- Citation key: `harinarayan1996cubes`.
- Authors: Venky Harinarayan; Anand Rajaraman; Jeffrey D. Ullman.
- SIGMOD 1996, pp. 205–216; proceedings DOI `10.1145/233269.233333`.
- [Bibliographic record](https://dblp.org/rec/conf/sigmod/HarinarayanRU96.html);
  [primary SIGMOD assessment](https://www.sigmod.org/sigmod-awards/citations/2006-sigmod-test-of-time-award-2/);
  [paper mirror](https://web.eecs.umich.edu/~jag/eecs584/papers/implementing_data_cube.pdf).
- Reviewed 14 December 2026: abstract-level triage and SIGMOD assessment only.
  The mirror's extracted body is corrupted; other mirrors and publisher full
  text were inaccessible. Full algorithms, approximation bounds and proofs
  were **not** read or audited.

## Established abstraction and research boundary

Materializing selected aggregate views can accelerate later queries when
storing every view is too expensive. View dependencies structure the selection
problem; the abstract describes greedy methods and storage/query tradeoffs.

Thus choosing which derived observations to retain is not itself a new
scientific problem. For numerical tensor observers, establish the exact query
family, valid derivations across transforms, acquisition cost, source lifetime
and physical service. Generic view selection does not supply these numerical
primitives automatically. Conversely, absence of an FP8 example in the abstract
does not prove an expressive limitation of the general framework. No specific
approximation guarantee is transferred without inspecting its assumptions.
