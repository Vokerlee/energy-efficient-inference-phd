# A Knowledge Compilation Map

- Citation key: `darwiche2002compilation`.
- Authors: Adnan Darwiche; Pierre Marquis.
- Journal of Artificial Intelligence Research17,229–264,2002.
- [Author-hosted primary paper](https://www.cril.univ-artois.fr/~marquis/darwiche-marquis-jair02.pdf).
- Reviewed12December2026: introduction, NNF definitions, Definition3.1,
  Section4 query definitions/result statements, conditioning/forgetting
  definitions in Section5 and the conditioning proof for NNF/DNNF/BDD classes.
  The full language hierarchy, all table entries and other appendix proofs
  were not independently audited; no compiler reproduced.

## Existing apparatus and numerical-transfer boundary

Knowledge compilation explicitly separates representation succinctness,
supported queries and supported transformations. Succinctness compares
existence of small equivalent representations, without requiring efficient
construction. Conditioning represents known assignments; forgetting removes
variables while preserving consequences about the remainder.

Thus preparing a compact query-specific state, restricting it as observations
arrive, or choosing a language by required operations are established ideas.
Polynomial query time is measured against compiled representation size;
it does not establish a small numerical controller or native memory latency.

Tensor applications must additionally specify finite arithmetic, retained
source information, acquisition, physical grouped reads and allowed future
consumers. Those obligations do not by themselves establish a new general
apparatus: compare a proposed representation/synthesis method against this
existing framework and its actual quantitative guarantees.
