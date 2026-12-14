# Edge Weighted Online Windowed Matching

- Citation key: `ashlagi2019windowed`.
- Authors: Itai Ashlagi; Maximilien Burq; Chinmoy Dutta; Patrick Jaillet;
  Amin Saberi; Chris Sholley.
- ACM EC 2019; DOI `10.1145/3328526.3329573`.
- [Primary author-hosted proceedings PDF](https://web.mit.edu/~jaillet/www/general/ec19.pdf).
- Reviewed 14 December 2026: Introduction, Section 2 model and Section 5.2
  lookahead formulation/statements. Main competitive proofs, finite LP argument
  and experiments not audited or reproduced.

## Existing apparatus and transfer limits

Vertices arrive over time; incident weights become visible when both endpoints
are present, and decisions must precede departure deadlines. The paper studies
adversarial and random arrival orders, batching and additional lookahead.

Thus postponing commitment, pricing future information and using windowed
matching are established approaches. A tensor partition model additionally
needs its actual source order, admissible adjacent groups, observation cost and
commit/replay interface. Random arrival order cannot be assumed for layer data.
Guarantees for maximizing saved value do not transfer unchanged to minimizing
total execution cost with a fallback baseline. Nor do abstract deadlines specify
raw operand retention or physical matrix-feeder service.
