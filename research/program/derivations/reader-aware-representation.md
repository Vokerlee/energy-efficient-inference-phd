# Reader-aware representation of shared activations

**Series.** [Representation](../SERIES.md#representation)

**Status.** Supporting correctness construction for a restricted class. The
[matched affine control](affine-baseline-equivalence.md) reproduces its payload
and direct-origin execution. No new compression mechanism or device gain.

**Basis.** This construction combines the existing
[mixed-reader result](../COMPOSITION.md#shared-translation-state-at-a-mixed-reader-cut),
[remaining-response state](../SERVICE.md#the-remaining-reader-response-determines-live-correction-state),
[finite format test](../FORMAT.md#exact-dyadic-residual-coding-before-irreversible-publication)
and [priced correction](../ARCHITECTURE.md#price-a-common-correction-for-normalization-and-matrix-readers).
The algebraic identities are reused.

**Limit.** Exactness below refers to real arithmetic on represented input
values. Native floating-point reassociation, quantization error, metadata
width and physical timing need the separate admission conditions below.

## The scientific question

Derive a shared activation representation from all pending consumers,
including where absolute values must be recovered. The target is a reduction
in activation payload, movement or lifetime, not a few metadata bits. The
method separates response preservation, remaining information and physical
admission. It does not solve general optimal scheduling.

## A class with a constructive answer

Let one activation contain n real represented values in a column vector x.
Its direct reader frontier contains two types of deterministic operations.

1. Centered normalization on coordinate gathers E_g, including LayerNorm
   and GroupNorm with fixed positive epsilon and nonzero elementwise gains.
   For m_g gathered lanes, P_g = I - 11^T/m_g removes their mean. The
   normalized response before the fixed affine output is

   $$N_g(x)=\frac{P_gE_gx}{\sqrt{\|P_gE_gx\|_2^2/m_g+\epsilon_g}}.$$

2. Exact affine readers W_j x + b_j, including fixed-weight matrix products,
   identity residuals and convolutions with an explicit gather/padding map.

Preserving every frontier response preserves arbitrary downstream graphs.
Moving transforms through later nonlinearities is not assumed. Gathers may
overlap. The dimension statement uses an unrestricted input domain.

Connect coordinates occurring together in each normalization gather. Let
J be the n-by-k matrix of indicators of the resulting k connected components.
Coordinates not used by a normalization are singleton components. Literal
constants in gathers are fixed vertices; components attached to them cannot
carry a freely varying origin and are omitted from J.

Choose one origin per component, collected in a vector a, and write

$$x=r+Ja.$$

Here r is a residual payload, not the output of a new matrix multiplication.
Choosing a representative coordinate as the origin gives one causal option
once that coordinate is visible. A min/max-derived origin generally requires
the complete component; its extra pass or retention must be priced.

## Combined proposition and construction

**Claim.** All translations invisible to every normalization reader form
exactly the range of J. Stack the pending affine readers into W_t at an event
t, and put B_t = W_t J. Conditional on the residual r, the minimum number of
real linear origin statistics needed for these readers is rank(B_t).
For fixed origins and reader retirements, those statistics have compatible
updates across events without rereading x.

**Proof.** The function z / sqrt(||z||^2/m + epsilon) is injective for
epsilon > 0: direction is preserved and radial magnitude is strictly
increasing. Nonzero affine gains preserve this property. Thus a translation
d is invisible to gather g exactly when P_g E_g d = 0, meaning d is constant
on that gather. The intersection of these requirements is precisely
constancy on each connected component, with zero on pinned components.

Each affine response can be recovered as

$$W_jr+b_j+(W_jJ)a.$$

If the stored origin information is C_t a, a necessary condition is
ker(C_t) contained in ker(B_t). Otherwise two origins with the same stored
statistic and the same residual produce different required affine outputs.
Consequently rank(C_t) is at least rank(B_t). Choosing a row basis C_t of B_t
attains this dimension, since B_t = D_t C_t for a fixed decoding matrix D_t.

After some readers retire, B_(t+1) contains a subset of the previous reader
rows. Therefore C_(t+1) = T_t C_t for a precomputable matrix T_t. Updating
z_(t+1) = T_t z_t retains the necessary origin responses. Once no remaining
reader depends on an origin direction, that direction can be discarded.
The updates make the cutwise statistics jointly attainable.

The dimension bound is among linear summaries. It is not a lower bound of
rank times one machine word for arbitrary finite encodings. With finite
origin alphabet A and fixed residual, the number of distinguishable states
is |B_t A|. Actual code widths and update scratch must be counted separately.
Staggered origin arrivals require the existing remaining-response model,
not the fixed-origin retirement argument above.

## Compiler and runtime procedure

1. Enumerate all actual readers, including aliases and residual branches.
   Build normalization components with union-find on gathered coordinates.
   This is near-linear in the gather description size and needs no activations.
2. Form W_j J by summing fixed coefficients within components. For convolution,
   use the real padding classes. Compile direct origin recovery, direct output
   correction and, optionally, a row-basis correction. Basis reduction is an
   offline algebraic operation and can be numerically ill-conditioned.
3. Give each reader a recipe: consume the residual invariantly, add a prepared
   correction, or reconstruct the original operand. Mark the last use of each
   required statistic. Model an unsupported reader as an identity consumer
   until its ordinary reconstruction completes.
4. At runtime choose a causally available origin, compute residual lanes and
   admit an available encoding. An exact integer encoding requires a common
   step, integral residual codes and a fitting code range. Otherwise use the
   validated approximate mode or the accounted fallback. Exact admission needs no calibration set, but its frequency is unknown.
5. Execute one common physical schedule and release state at the certified
   events. A minimum-dimension basis is optional: direct origins may be cheaper
   after coefficient widths, reconstruction and ports are charged.

For k origins and M affine outputs, direct correction costs at most kM
scalar multiply-add terms per origin set. Spatial broadcast requires shared
origins and coefficient sums. For a small shared origin set this can avoid an additional activation-sized
GEMM. Large origin sets or origins varying at every position can instead
require comparable matrix work and must be rejected when it exceeds the
allowed overhead. Scalar correction and decoding are never free.

## Concrete mixed-graph use

Consider a shared source feeding GroupNorm and a 1-by-1 residual projection.
One common origin over each complete GroupNorm group leaves that branch's
ideal normalized response unchanged. The projection needs only its fixed
component sums applied to the origins, alongside its ordinary multiplication
of the residual payload. Later SiLU on the normalized branch receives the
same value. This gives one shared storage contract.

A buffer can carry an origin/scale descriptor and a reader recipe, with
reconstruction only where required. Existing compiler instructions are the
first baseline. New ISA support needs a priced advantage over that baseline.

The main potential saving is the size and movement of r relative to x.
If both occupy the same storage and issue format, removing a few origin
statistics is generally not a convincing accelerator contribution.

## Full resource admission

At every event compare total simultaneous raw payload, coded payload, live
metadata, fallback and scratch. A smaller final record does not establish a
smaller peak. Shared-port loads, encoding, corrections and reconstruction must
fit one dependency-respecting calendar and the original deadlines.

Compare at the same receiver accuracy against raw execution, ordinary affine
quantization with direct zero-point handling, compiler fusion and early
execution of the sensitive reader followed by in-place normalization.
The [SDXL control](../ARCHITECTURE.md#compare-late-shortcut-recoding-with-early-projection)
already defeats a uniform recoding claim under its stated lifetime assumptions.
This archive is a negative control, not positive validation of the candidate.

Dynamic fallback that needs the full raw buffer cannot justify removing that
worst-case capacity. It may still reduce typical traffic. Guaranteed capacity
reduction needs a guaranteed input contract or an explicitly paid spill path.

## Precision, convolution and counterexamples

If residual encoding produces error eta and metadata decoding produces
correction error xi_j, the ideal affine-reader error is W_j eta + xi_j.
For the full normalization response F_g = diag(gamma_g) N_g + beta_g,
an absolute bound is

$$\|\widehat F_g-F_g\|_2
\le \frac{\|\gamma_g\|_\infty}{\sqrt{\epsilon_g}}
       \|P_g E_g\eta\|_2.$$

Gamma_g is the fixed gain vector. This follows from the maximum derivative
norm of the normalized map and is often too loose for admission. It is not
an automatically justified final-task tolerance. Finite arithmetic introduces
additional error and reassociation can change even an exactly encoded input's
rounded output. The theorem does not establish bit identity to an existing kernel.

- Two coordinates in one normalization, x=(0,2), can be centered separately
  to residual (0,0). Discarding both origins changes the normalized response.
  Per-tile origin choices need not be compatible with a larger normalization.
- SiLU is not translation invariant. An origin removed before SiLU cannot
  generally be restored by a fixed bias after the next matrix product.
- RMSNorm lacks the centering symmetry used here. It cannot inherit this
  construction simply because it is a normalization.
- A zero-sum convolution kernel may ignore a common origin in an interior
  window but require it at a zero-padded border. Use the actual valid offsets.
- im2col and Winograd implement the same spatial operation in exact
  arithmetic, so they share that semantic obligation. Their transformed
  ranges, rounding, intermediate storage and service cost can differ.

## What is established and what would be the contribution

[Computational sufficiency](../../../literature/papers/2018-vu-computational-sufficiency.md)
already formalizes reductions relative to procedures.
[OS+](../../../literature/papers/2023-wei-outlier-suppression-plus.md)
already migrates shifts/scales into linear and residual paths.
[QuaRot](../../../literature/papers/2024-ashkboos-quarot.md) uses normalization
invariance for quantization, and
[I-BERT](../../../literature/papers/2021-kim-ibert.md) already handles nonlinear
operations with integer-only approximations. None of these primitives is ours.

The research hypothesis is that joint transformation compatibility,
remaining-reader state and legal materialization yield useful choices
missed by local quantization/fusion under a matched hardware budget. This is more
specific than claiming to have invented shifts, sufficiency or liveness.
Priority over existing compilers remains unestablished.

The [matched comparison](affine-baseline-equivalence.md) now closes the claim
of a new shift-and-correction compression mechanism. It retains the graph
compatibility argument, but an independent synthesis contribution still
requires a guarantee beyond those known rewrites. Do not start a model sweep
to rescue ordinary recentering as the dissertation center.
