# Grid Games: The Power of Multiple Grids for Quantizing Large Language Models

- Citation key: `egiazarian2026gridgames`.
- Authors: Vage Egiazarian; Erik Schultheis; Andrei Panferov; Earl Killian;
  Torsten Hoefler; Dan Alistarh.
- arXiv:2605.12327v1, 12 May 2026; preprint.
- [Primary text](https://arxiv.org/html/2605.12327v1).
- Reviewed 13 December 2026: Sections 3.1–3.3 definitions, Theorem 1 statement/
  proof sketch, Lemma 2 and Corollary 3 statements; Section 4.4 grid/scale/
  selector and matmul decomposition. Appendix proofs and experiments not audited.

## Existing theory and implementation boundary

The paper formalizes choosing among multiple grids per absmax-normalized block.
Its no-asymptotic-advantage theorem assumes i.i.d. coordinates with bounded
essential supremum. The expected MSE objective and small-group grid selection
are established comparators. “PO2” here refers to a choice of two grids, not
necessarily a power-of-two scale requirement.

The inspected SFP4 construction uses shifted weight grids, selector metadata and
an activation-block-sum correction to a native matrix product. Its optional
weight-scale search is prepared offline. A format label alone therefore does
not specify decode, correction or storage cost.

These results do not directly give a pointwise guarantee under restricting a
block, a common-absolute-error acceptance rule, or a cumulative physical grouping
certificate. Changing the objective or grouping requires an explicit transfer;
the theorem's distributional assumptions cannot be omitted.

## Proof refresh: what becomes homogeneous

On 15 December 2026, the no-asymptotic-advantage proof in Appendix B.2 was
read, including its compact-grid uniform-convergence and random-normalization
steps. It obtains a deterministic limiting loss profile under bounded i.i.d.
coordinates. A shared block context can change that premise even when the
one-coordinate marginal is unchanged. Correlation by itself does not imply
an advantage, and this reading supplies no measured tensor-source model.
Other appendix results, kernel code and experiments remain unaudited.
