# The Complexity of Verifying Feedforward Neural Networks in Quantised Settings

- Citation key: `alsmann2026quantisedverification`.
- Authors: Eric Alsmann; Martin Lange; Marco Sälzer.
- IJCAI 2026, pages 4135–4142; DOI `10.24963/ijcai.2026/460`.
- Primary sources: [proceedings](https://ijcai.org/proceedings/2026/460),
  [author manuscript, v1](https://arxiv.org/html/2605.29537v1).
- Focused reading, 15 December 2026: abstract, introduction and Section 3
  problem definitions. Later complexity proofs and Appendix A not audited;
  no solver reproduction.

## Existing result and relevant distinctions

Classifies reachability by arithmetic representation and specification
language. Fixed-arithmetic quantized networks have NP-complete verification
under the studied LP and BV specifications. The introduction separates
previous PSPACE-hardness from completeness and warns against attributing
all complexity differences to quantization alone.

Its dynamically quantized formulation supplies the finite arithmetic as
part of the verification instance, separately from a rational network.
That term does not establish an online activation-statistics controller or
a hardware algorithm choosing precision during inference.

## Consequence for our research

A complete apparatus must declare its source domain, arithmetic, input and
output predicates, and whether precision is fixed or supplied. Universal
all-input verification, one observed-input decision and restricted linear
rounding criteria are different problems. These worst-case classifications
do not prove our controller expensive or a proposed shortcut impossible.
A useful structural certificate must show which declared restrictions make
its narrower decision tractable; the general classification is existing work.
