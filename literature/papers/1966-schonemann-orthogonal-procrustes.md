# A Generalized Solution of the Orthogonal Procrustes Problem

- Author: Peter H. Schönemann
- Venue: *Psychometrika*, 31(1), 1–10, 1966
- Sources: [Publisher](https://doi.org/10.1007/BF02289451), [Stanford-hosted copy](https://web.stanford.edu/class/cs273/refs/procrustes.pdf)
- Reading scope: Publisher abstract and indexed primary text introducing the orthogonal constraint and the rank-deficient case.

The paper solves least-squares alignment of two matrices by an orthogonal transformation and includes rank-deficient inputs. Expanding the residual norm turns the fit into a trace maximization under that constraint. This gives a classical tool for reasoning about source observations that preserve inner products while leaving absolute orientation unknown.

For activation errors, a known source Gram matrix constrains the mutual inner products of residual vectors. The spectral alignment argument can compute the greatest scalar error among consistent orientations at a fixed linear receiver. The application adds a receiving matrix graph, available observations, finite-arithmetic ranges and an acquisition deadline. Those requirements are outside the original alignment problem. If quantizer cells or additional coordinate measurements restrict orientation, the unrestricted extremum is an upper bound for that smaller feasible set.
