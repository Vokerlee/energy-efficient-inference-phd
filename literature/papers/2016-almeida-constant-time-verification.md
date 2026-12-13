# Verifying Constant-Time Implementations

- Citation key: `almeida2016constanttime`.
- José Bacelar Almeida; Manuel Barbosa; Gilles Barthe; François Dupressoir;
  Michael Emmi. USENIX Security2016,53–70.
- [Publisher](https://www.usenix.org/conference/usenixsecurity16/technical-sessions/presentation/almeida);
  [primary PDF](https://files.usenix.org/s3fs-public/cdn/sec16_paper_almeida.pdf).
- Reviewed13December2026: introduction, Section3/Definition1, Section4/
  Figures7–9/Theorems1–2 and formalisation-scope paragraph. Artifact,
  appendices and performance were not reproduced.

## Existing observable-equivalence machinery

Product programs compare executions whose internal values may differ while
specified observation traces agree. Output-sensitive construction records
histories across annotated benign divergent regions. The paper distinguishes
its Coq-proved output-insensitive reduction from the output-sensitive extension.

The leakage models considered include branch observations; arbitrary equal
total cost is weaker than their trace-equivalence requirement. Do not claim
that the optimized construction directly verifies every equal-score example.

For adaptive simulation, equality of relevant statistics with unequal tensors
is therefore a relational proof obligation, not a new general principle.
A numerical model needs native arithmetic, legitimate source coupling and
explicit acquisition costs. Public-input/output annotations and security
assumptions are not automatically neural-policy contracts. No neural controller,
energy benefit or simulator speedup was established by this reading.
