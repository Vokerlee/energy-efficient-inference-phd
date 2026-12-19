# How Many Neurons Does it Take to Approximate the Maximum?

Itay Safran, Daniel Reichman and Paul Valiant.
[Preprint, 2023](https://arxiv.org/abs/2307.09212).

The authors study approximation of a maximum by neural networks under
depth and width constraints. Table 1 separates bounds by target error
and architecture. The introduction also discusses exact computation
by a reduction tree.

For a staged computation, specify whether intermediate continuous values
can cross a storage boundary and whether a later decoder sees the original
inputs. A network width bound and a bit bound for saved scalar fields
then address different resources.

Reading scope was the abstract, introduction and Table 1 in the preprint.
Individual approximation bounds and their proofs were not audited.
