# How to Tackle Integer Weighted Automata Positivity

- Citation key: `boichut2009positivity`.
- Authors: Yohan Boichut; Pierre-Cyrille Héam; Olga Kouchnarenko.
- Publication: RP 2009, 79–92; DOI10.1007/978-3-642-04420-5_9; author publication record confirms title/year.
- [Primary text inspected](https://publiweb.femto-st.fr/tntnet/entries/233/documents/author/data).
- Focused reading, 14 December 2026: Abstract, Introduction, Section 1.1 definitions and Section 4 pruning Proposition 2/Lemma 1 and exploration description; omitted proof dependencies, rewriting procedure and experiments not audited or reproduced.

## Existing apparatus and transfer limits

Positivity rather than exact cost evaluation is already a substantive verification objective. The paper treats nondeterministic max-plus automata and uses reachability abstractions and pruning to support semi-decision procedures.

This prevents presenting “retain only enough cost information for a verdict” as a new general principle. Its nondeterministic maximum-over-runs semantics is different from the signed sum along one deterministic paired execution. General undecidability or nontermination statements cannot be transferred to that restricted graph without checking the semantics. No specific opposite-cycle criterion is attributed to this paper.
