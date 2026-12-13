# The Sparse Abstract Machine

- Citation key: `hsu2023sam`.
- Authors: Olivia Hsu and colleagues.
- Publication: ASPLOS2023, volume3,710–726; DOI10.1145/3582016.3582051.
- Sources: [primary v2](https://arxiv.org/html/2208.14610v2),24March2023.
- Reviewed:13December2026. **Focused primary reading:** Sections3.2,3.6–3.7, evaluation setup and Section6.4 finite-constraint example. Other primitives/compiler derivations and implementation not audited or reproduced. Supersedes initial abstract-only triage.

## Existing abstraction and comparison boundary

Coordinate, value and reference streams carry stop/done tokens. Reducers may retain explicit zeros or remove empty fibers; coordinate droppers can remove computed zero values and their coordinates. Value-dependent structure therefore already has a representation.

The default cycle-approximate evaluation uses infinite queues and simplified memory. The separate finite-hardware example models buffering, bandwidth and fixed-memory tiling; SAM must not be dismissed as unable to express finite storage.

These sections do not establish the specific native-arithmetic, shared-source comparison certificate sought here. Nor does that prove the wider apparatus cannot express it. Native operation order, uncertainty acquisition and a useful solver/certificate cost require additional construction. No new intermediate representation is justified merely by combining streams, sparsity and memory.
