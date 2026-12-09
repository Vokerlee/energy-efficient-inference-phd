# Counterexample Guided Neural Network Quantization Refinement

- Citation key: `matos2024ceg4n`.
- Authors: Matos Jr., João Batista Pereira; de Lima Filho, Eddie B.; Bessa, Iury; Manino, Edoardo; Song, Xidan; Cordeiro, Lucas C..
- Source: [primary text](https://artefacts-discovery.researcher.life/full_text/DA-2/2f/2f32d6da69d23bd29da537f8af5b48bb/full_text/7b9b2032ceab4bbc289f1b8f8ef533a8.pdf).
- Reviewed: 2026-12-10. **Focused primary reading**: Accepted author manuscript, Section IV, Definitions 4.1–4.2 and optimization (14); 2022 predecessor also inspected. No reproduction.

## Mechanism and comparison boundary

Search proposes a per-layer weight-width vector, then an equivalence checker
either validates the candidate on the declared domain or adds a counterexample.
The objective weights bit widths by layer size; this is not measured system
energy. Verification engines and chosen equivalence relations determine the
semantics of an accepted result.

Counterexample-guided quantization search is established. The reviewed vector
assigns one width per layer, rather than synthesizing a current-activation
hardware policy with bounded state. That difference is a possible question,
not novelty proof. A proposed policy search must charge observability, state,
switching, fallback and native execution; replacing the application name is
insufficient.
