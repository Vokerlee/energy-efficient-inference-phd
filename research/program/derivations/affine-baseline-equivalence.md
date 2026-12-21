# What remains beyond an affine activation format?

**Series.** [Representation](../SERIES.md#representation)

**Status.** Analytical comparison. The shift-and-correction mechanism is not
an independent compression contribution. A multi-reader compilation method
remains a hypothesis, with no established implementation advantage.

**Basis.** The [reader-aware construction](reader-aware-representation.md),
[Jacob et al.](../../../literature/papers/2018-jacob-integer-quantization.md),
[OS+](../../../literature/papers/2023-wei-outlier-suppression-plus.md) and
[CentriQ](../../../literature/papers/2026-jovanovic-centriq.md).

**Limit.** The comparison fixes encoding decisions and legal arithmetic
rewrites. It does not show that an existing compiler discovers the same
decisions, that every quantization format permits free origins, or that
metadata reduction can never improve a constrained schedule.

## A concrete control, without granting it the proposed state reduction

Use the construction's notation: x has n activation coordinates; J contains
k component indicators; a contains their origins. Let q be integer payload
codes and S a diagonal map of positive scales, shared where the format
requires. The represented activation is

$$\widehat x=Sq+Ja.$$

Define the control to store the same q, scales and direct origins a. It uses
the same origin-selection rule, rounding, saturation and fallback, with the
same observation times. This is a general affine format, not necessarily
an integer-zero-point hardware format. No rank reduction of a is granted
to the control. Its permitted consumer rewrites are explicit below.

**Payload equivalence.** For every admitted encoding in this class the
control stores exactly the same payload bits and represents exactly the
same activation. Relabeling Sq as a residual changes neither fact. This
holds also for input-dependent origins and approximate residual codes;
it makes no claim that the approximation meets a task's accuracy target.

For a fixed affine reader with weight matrix W and bias b, both can compute

$$W\widehat x+b=W Sq+b+(WJ)a.$$

WJ is prepared from the same weights in both paths. Expanding zero-point
corrections outside the principal integer product is established in Jacob
et al., Sections 2.1–2.3; migration of shifts/scales is explicit in OS+,
Section 4.1.2. Neither identity requires another activation-sized GEMM.
If W is approximated, both controls must use the same weight path and the
same choice of original or approximated coefficients for the correction.
Bypassing weight quantization for that correction is not a new primitive:
CentriQ, Section 4.2, already does so for a current-token mean.

For the centered normalizers in the construction, P_g E_g J=0, so

$$N_g(\widehat x)=N_g(Sq).$$

The control can use this explicit rewrite without reconstructing the origin
on that branch. A comparison that forces it to materialize a full tensor
before every normalizer measures a restriction of that compiler or kernel,
not an unavoidable limitation of affine quantization. Scaling is not silently
removed from the normalizer: Sq, rather than q, remains its operand.

These substitutions preserve every direct reader's ideal response, hence
the downstream responses. The observation rule and the core multiplication
operands can be identical. Their existence does not prove that the control
selects a globally optimal grouping or schedule.

## Dynamic values do not require a different algebra

A compiler can fix the algorithm while a and S depend on current input.
Compare identical runtime information, not a live origin with an oracle
origin or with a deliberately constant calibration parameter. Runtime
correction still costs work; unlike a fixed origin, it generally cannot be
folded into one permanent bias. The control must pay that same work.

CentriQ is a direct antecedent for this boundary: its Section 4.2 computes
the current token's mean and range statistic, then restores the mean through
a prepared weight-row-sum vector. OS+ uses prepared shifts, so it alone
would not settle the live-parameter comparison. These sources establish
primitives, not our entire multi-reader compilation procedure.

## What is and is not equal on hardware

If the candidate retains direct origins, give both paths the same packing,
arithmetic operations, coefficients, instruction order and physical layout.
Each encoding, read and correction event then has an identical counterpart.
Every feasible schedule for one is feasible for the other at the same
cost. The optimum over this shared schedule set is consequently equal.
This is an implementation correspondence, not an assumption that all
algebraically equivalent floating-point expressions round identically.

In particular, executing a normalizer on Sq can differ from executing a
native floating-point normalizer on a reconstructed tensor. Both paths need
the same validated permission to reassociate. A fixed dequantize-first
contract changes the feasible set and must be named as such.

The candidate's optional summary C_t a of rank rho_t can differ from the
control's direct origins. Payload codes and principal matrix work still
coincide, but state lifetime, coefficients, scratch, ports and correction
work can change. If each direct origin uses w_a bits, its entire live storage
is at most k w_a bits. Thus eliminating that storage alone cannot save more
than k w_a bits at an event; basis metadata and scratch reduce this bound.
There is no general equal-word-width or rank-times-word guarantee.

This is not a bound on total traffic or latency: a repeatedly used origin
can be read many times, and a small storage difference can cross a capacity
threshold. Such an effect would require its own full comparison. The
[earlier rank comparison](../history/V4.md#v4-002) also identifies a classical
linear-realization antecedent; the rank formula alone is not a new result.

## A format distinction that must not be mistaken for graph novelty

Jacob et al. use x=s(q-z) with integer zero point z. A free origin a in
x=sq+a is more general. With q in {0,1}, s=1 and a=1/2, the represented
pair is (1/2,3/2). No integer z produces this pair at that scale and code
budget. A victory against that restricted format does not establish a
multi-reader contribution. Zero padding, origin precision and conversion
service must also be priced when proposing the more general format.

## Decision and retained value

Close the claim that residual-plus-origin storage and cheap GEMM correction
constitute a new compression mechanism for this class. Dynamic origins do
not rescue that claim. No network sweep is needed to establish this result.

Keep the normalization-component analysis, reader obligations, counterexamples
and finite-arithmetic admission as a correctness construction. They may
support a graph-level synthesis method, but a theorem assembling known
primitives does not establish either priority or useful synthesis by itself.

The unresolved scientific distinction is a method that derives a better
feasible choice of representation, materialization and service from a graph,
with a guarantee beyond applying the same known rewrites. Any continuation
must identify that guarantee and the baseline it exceeds before introducing
another example. Ordinary recentering is a supporting component, not the
proposed dissertation center. No device gain or total equivalence of all
multi-reader algorithms has been proved here.
