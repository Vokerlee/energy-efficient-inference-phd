# Sparseloop: An Analytical Approach To Sparse Tensor Accelerator Modeling

- Citation key: `wu2022sparseloop`.
- Authors: Wu, Yannan Nellie; Tsai, Po-An; Parashar, Angshuman; Sze, Vivienne; Emer, Joel S..
- Publication: MICRO, 2022.
- Source: [paper](https://arxiv.org/abs/2205.05826v3); [full text reviewed](https://arxiv.org/pdf/2205.05826v3).
- Reviewed: 2026-11-08. Status: **full-text focused reading**.
- Reading focus: Representation, gating/skipping taxonomy, density models, and validation.
- Evidence: Analytical model validated against selected sparse accelerators; expanded arXiv version.

## What it establishes

Models sparse-format overhead and distinguishes gating from skipping while estimating action counts using density models.

## Relevance to our goals

A method for testing whether sparsity avoids cycles, traffic, or only switching.

## Limits and transfer conditions

Validation on selected patterns does not guarantee accuracy for correlated runtime activation masks. New metadata and control actions need explicit characterization.

## Focused revisit: actual data and mapping-dependent action support

Reviewed13December2026: primary v3 Sections5.3.2–5.4, Table4 and the
leader/follower example. No implementation or validation was reproduced.

Table4 includes fixed-structured, uniform, coordinate-dependent banded and
actual-data models. The framework must not be described as supporting only
independent scalar densities. Section5.3.4 derives the relevant all-zero leader
tile from reuse in the mapping: a single value and a reused column can give
different eliminated follower accesses. Section5.3.5 propagates effects through
traffic; Section5.4 distinguishes actual/gated/skipped action costs, bandwidth
and the energy backend.

Coarse-grained activity closure and mapping-sensitive sparse work therefore
have explicit prior support. A proposed robust comparison over numerically
uncertain sources needs its own contract and priced acquisition; these sections
do not alone establish such a certificate, nor prove that an extension is
impossible. Component actions, total cycles and physical energy remain distinct.
