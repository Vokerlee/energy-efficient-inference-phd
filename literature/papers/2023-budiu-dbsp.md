# DBSP: Automatic Incremental View Maintenance for Rich Query Languages

- Citation key: `budiu2023dbsp`.
- Authors: Mihai Budiu; Tej Chajed; Frank McSherry; Leonid Ryzhyk; Val Tannen.
- Publication: PVLDB16(7),1601–1614,2023; DOI10.14778/3587136.3587137.
- Source: [published primary paper](https://www.vldb.org/pvldb/vol16/p1601-budiu.pdf).
- Focused review,13December2026: Sections2.2–3, Definition3.1/Proposition3.2/Theorems3.3–3.4 and Section7.2 fallback discussion. Proof report, Lean and implementation not reproduced.

## Existing apparatus and research boundary

Already defines incremental computation by stream differentiation/integration,
with composition and linear/bilinear rules over abelian-group values. Custom
primitive implementations supply efficiency; a valid generic transformation
can still reconstruct the whole input and do full work.

This is direct adjacent prior for generating sparse numerical corrections.
Ordinary rounded FP addition is not the required group operation, but native
words can be represented in a different group and numerical operations lifted
as functions. The unresolved obligation is therefore a useful efficient native
primitive and paid resource guarantee, not mere expressibility or a new name
for a change-calculus framework.
