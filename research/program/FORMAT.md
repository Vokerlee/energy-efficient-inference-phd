# Producer guarantees for a finite activation format

[Map](README.md) · [Early commitment](ADMISSION.md#when-a-software-descriptor-can-permit-early-commitment) · [Service](SERVICE.md)

A format descriptor can be established by the operations that
produce a tensor. This requires a guaranteed input domain and
numerical semantics at the annotated edge. An observed range
or a bound on magnitude alone cannot certify exact transport.

## A compositional sufficient condition

Work in a common dyadic unit. Represent the possible values of
an integer-valued edge by a range and a congruence
$x\in[l,h]\cap(a+g\mathbb Z)$. Use $g=0$ for a fixed value.
For an exact integer affine expression $y=c+\sum_j w_jx_j$,
bounds on its minimum and maximum follow by using the endpoint
appropriate to each signed coefficient. Its residue is
$c+\sum_j w_j a_j$ modulo
$$
g_y=\gcd_j(|w_j|g_j).
$$
Every deviation from the proposed residue is a sum of multiples
of the terms in the gcd. Combine repeated coordinates before
applying the rule, so that a known cancellation is preserved.
For independently variable grid indices each containing two
consecutive values, the stated gcd is also the greatest
guaranteed common divisor of output differences. Varying just
one input generates the associated difference $w_jg_j$.
Correlation may yield a stronger divisor or a tighter range.
The rule is sound without claiming that every point on the
output lattice is attained.

A selection from two branches needs a descriptor covering both
if the branch is not yet resolved. For grids with residues
$a_1,a_2$ and steps $g_1,g_2$, a sound common step is
$\gcd(g_1,g_2,a_1-a_2)$, with the union of ranges enclosed.
For ReLU, a fixed active region preserves the input grid and an
inactive region is zero. When both cases are possible, also
include zero in the congruence, so a safe step is $\gcd(g,a)$.
Other nonlinear operations or a finite rounding boundary need
a verified transfer rule. Exact integer or dyadic expressions
may be transported as exact only if the actual intermediate
widths, representation and rounding permit that evaluation.

For an exact symmetric code $y=sq$, $|q|\le M$, the step *and*
residue of the output must be compatible with $s$, and the
extent must stay inside $Ms$. With an affine code $y=a_c+sq$,
subtract the known offset before checking compatibility. If a
receiver consumes offset-coded values, it must either reconstruct
them or include the offset contribution in the same arithmetic
contract. A matrix can precompute the contribution of a fixed
offset, but reassociation and different prescaling can change
floating-point results. None of these proofs grants an array
mode with unsupported exact signed arithmetic.

## Consequence for one and two Winograd axes

Take the real dyadic input transform for $F(2,3)$, with the
four rows $d_0-d_2$, $d_1+d_2$, $d_2-d_1$ and $d_1-d_3$.
Assume the producer is guaranteed to emit odd integers in
$[-127,127]$. For example, an exact affine epilogue
$d=2z+1$ on a declared $z\in[-64,63]$ has this property.
No calibration on input values is needed for that contract.
Each transformed coordinate is even and lies in $[-254,254]$.
It therefore has an exact signed eight-bit code at scale two.
A magnitude-only test at unit scale instead needs a wider code
for the full extent. An im2col path reads the original words
at unit scale and does not have this conversion. The choice of
scale depends on the lowering and the producer contract.

For the two-axis separable transform on a product patch, each
result is a signed sum of four odd values. It lies in
$[-508,508]$ and is even. The step is still two: the four source
positions are distinct, and changing one by two changes the
result by two. The extreme magnitude 508 is reachable for a
suitable independent choice of signs. Thus scale two does not fit
the full transformed range in signed eight bits; raising the
scale to four loses exactness on reachable values. Equivalently,
the fixed output coordinate attains 509 even levels, too many
for a single eight-bit affine code. The exact conclusion for one
axis cannot be applied twice. The mathematical inverse and final
output obligation must still be matched when comparing axes.

A ReLU on the source can invalidate the one-axis proof: zero and
odd positive values are both possible, so a subsequent pair sum
can be odd. A ReLU *after* the even transform preserves
divisibility by two. The same operations in a different order
carry a different format guarantee. These are analytical cases
for a specified source domain. They illustrate how the
[coefficient and lowering analysis](../../notes/others/convolution/coefficient-ring-and-convolution-lowering-rank-20261217.tex)
can be connected to an early transport guarantee. The archived
[axis service counts](SERVICE.md#a-consequence-for-mixed-convolution-paths)
still charge input preparation, weights, vector service and result
traffic as separate conditions. An exact scale descriptor for
the input does not establish those budgets or a measured network gain.

## Test of the interface decision

Bind the descriptor to a graph edge and to the producing numerical
configuration. On the declared input domain, select an exact
transport before the first transformed operand is published.
Compare to the best fixed representation at the same endpoint
and charge the descriptor, preparation, output order, and any
conversion. If the preceding operation is a branch or unknown
arithmetic capable of breaking the proof, restrict the domain with
an explicit contract or admit a priced escape. This is a structural
format choice. A runtime observer is only beneficial where the
static residual uncertainty leaves more than one worthwhile action.

## A weight-only bound for a partial accumulator

Use the staged reference in the
[ConvNeXt full-row archive](https://github.com/Vokerlee/tensor-inference-experiments/blob/00517806b0e2c85cd9b7afc967e1cbc821cd9ce7/reports/statistics/2026-12-04-full-row-accumulator/README.md).
Per K block $j$, let the integer activation codes satisfy
$|a_i|\le A$, the prepared integer weights be $w_{ij,c}$ for
output column $c$, and the scale of that output contribution
be $2^{e_{j,c}}$. The archive's
[integer-dot check](https://github.com/Vokerlee/tensor-inference-experiments/blob/8a74090664cea8a48d180de02898646fcea79841/scripts/probe_full_row_accumulator.py)
acquires the codes and checks each K256 dot against $256\cdot127^2$.
For a compiler certificate use the integers' guaranteed input
domain instead of observed dot magnitudes.

Fix a checkpoint and a shared exponent $\ell$ no greater than the
block exponents being represented. Each aligned integer partial
and its prefix sum obey the column bounds
$$
B_{j,c}=2^{e_{j,c}-\ell}A\sum_{i\text{ in block }j}|w_{ij,c}|,
\qquad
C_{k,c}=\sum_{j\le k} B_{j,c}.
$$
If the input codes can vary independently and span the endpoints
$\pm A$, the aligned exact prefix can attain $C_{k,c}$ by aligning
its input signs with the weight column. Without independence it
is a safe upper bound. These weight norms can be precomputed
without activation calibration. Scale exponents or upper bounds on
their spread must arrive before the representation is committed.
Check all prefix bounds, operand casts, exponents, zero conventions
and representable widths of the staged reference. If its casts
and partial sums are all exactly representable, storing the
aligned integer gives the same value as that stage of the
reference. If even one reference addition rounds, an exact-real
sum alone does not certify the representation. The
[exact-prefix note](../../notes/others/precision/exact-prefix-retirement.tex)
gives the constructive conditional alignment update.

### Which checkpoint deserves a 24-bit reservation?

For symmetric signed codes $[-127,127]$ and K256, one unscaled
block has magnitude at most 4,129,024. At a *common* compatible
exponent, two blocks fit signed24 with bound 8,258,048, while
three can reach 12,387,072 and cannot be guaranteed to fit
signed24 at that exponent. The compiler can therefore grant
an unconditional two-block reservation for this declared domain,
with no dynamic escape check for that width. Even the code
alphabet matters. If both operands may use $-128$, two K256
groups can reach positive $2^{23}$, which exceeds the positive
endpoint of signed24 by one.

A one-bit exponent difference between two symmetric blocks can
already falsify the same guarantee. Give one block the coarse
exponent $\ell+1$ and the other exponent $\ell$. Take dot values
$P=4{,}129{,}024$ and $P-127$, respectively; these are attainable
by reducing one activation code from 127 to 126 in the finer
block with all weights 127. The aligned sum
$3P-127=12{,}386{,}945$ is odd and exceeds $2^{23}-1$.
It is an exactly representable binary32 integer before the
finite power-of-two scale is applied. No coarser dyadic grid
can encode this odd value exactly as signed24. Hence the
failure is not just due to choosing a pessimistic shared
exponent. A narrower learned weight column or tighter guaranteed
activation bounds can restore the guarantee when their aligned
sum satisfies the same bound. These are worst-case input
statements, not claims that the archived rows have this pair
of blocks.

### Consequence for the memory proposal

A codec can skip the dynamic escape operation only when the
scale and code contract prove that every value in the saved
checkpoint fits. Otherwise the raw or wider reservation must
remain available until its verification completes. The
[ConvNeXt physical feedback control](https://github.com/Vokerlee/tensor-inference-experiments/blob/2b1c8639679ad9f71b43ca48285192552ac7ea7e/reports/statistics/2026-12-20-convnext-full-panel-feedback/README.md)
saw no INT24 escape on its captures, but reserves no escape path
in that comparison. The static condition above specifies what
would be needed to remove that caveat on a declared stage.
It also preserves the stronger existing-interface result:
when two FP32 roles can share one slot, narrowing the feedback
is not automatically preferable to exact FP32 reuse. Evaluate
the certified INT24 route where the bound holds and the
strong FP32 control at the same placed deadline, with both
encoder service and address sharing charged. This is a joint
format-and-placement decision, not a recommendation to add an
INT24 datapath to an unverified array.

## When narrower checkpoints can beat address reuse

A live-state lower bound separates two cases. If two lifetimes
are disjoint, an exact wide alias can remove an entire reservation
without changing arithmetic or adding encoding work. If the
lifetimes overlap at a compulsory cut, aliasing alone cannot make
the contents share addresses. Any narrower path must then show
both a representable width and a legal way to attain that width
before the cut.

Consider a cut at which $J$ panels remain simultaneously live
under a fixed physical schedule. Panel $i$ has $m_i$ scalar
values and a fixed independently addressable encoding of $b_i$
bits per value. With $H$ bits of compulsory metadata, staging
and other live state, any implementation in this encoding class
needs
$$
B\ge H+\sum_{i=1}^{J}m_i b_i
$$
bits at that cut. Alignment can strengthen the bound. A
uniform width no greater than
$\lfloor (B-H)/\sum_i m_i\rfloor$ is necessary. A different
schedule can change the set of live panels. A cross-panel code
changes the representation class and requires its own decoding
and live-state bound.

A heterogeneous layout needs a joint fallback guarantee. For
equal-size panels, if each of $J$ panels starts with an
approved narrow width $b$ but at most $f$ of the panels may
require the original width $w>b$, the encoding reservation
must cover $m(Jb+f(w-b))$ bits when those $f$ fallbacks can
coincide. A per-panel success rate does not bound $f$. It takes
a joint source guarantee, a legal cut-time capacity guard with
a different schedule on failure, or enough space for every
original-width record. The original operands must remain
available until the format is committed. A capacity guard also
needs a feasible fallback calendar by the same deadlines.

### Compare the two recorded cuts

- **One live feedback context.** In the [ConvNeXt result
  comparison](ARCHITECTURE.md#a-bounded-architectural-prediction),
  a 128-row exact FP32 alias needs 66,560 B. The separate exact
  INT24 control needs 117,248 B to preserve the same
  9,216 / 372,224 tick endpoints in that feedback order. The
  smaller numerical width is still a larger allocation under
  that comparison. Removing an INT24 escape check by proof does
  not eliminate the separate result context. Exact aliasing is
  therefore the strong control.
- **Nine simultaneous feedback contexts.** In the
  [SANA output feedback calendar](https://github.com/Vokerlee/tensor-inference-experiments/blob/536a9e4f8e2554163d441507edc0225c43b1e240/reports/statistics/2026-12-20-sana-output-feedback-lease/README.md)
  the fixed early order has nine live $64\times128$ panels
  between the last two passes. Each bit per scalar costs
  1 KiB per panel. Even an optimistic exact 24-bit payload
  requires 216 KiB before staging or metadata. Under the 192 KiB
  cut budget a uniform independent-record format needs at most
  21 bits even if metadata and staging are free. If the only
  offered widths were 24 and 16, at least three panels would
  have to use 16 bits at that cut, before any overhead. One
  32-bit fallback raises that requirement to at least four.
  The archive gives no exact 16-bit certificate for those
  states. Its paid half-width variant also misses protected
  times. Neither the ConvNeXt arithmetic guarantee nor its
  one-context reuse can be imported here.

This rules out a 24-bit-only change for the *all-nine* schedule
under the stated cap without pricing a codec. It leaves legal
alternatives: admit fewer simultaneous panels, change when the
wide state is retired, or prove a lower jointly feasible width
with paid handling of exceptions. The archive's exact three-
and six-panel controls price a partial change in the early
schedule. A physically meaningful follow-up must compare them
before proposing another narrow all-nine path. Keeping more
weights resident or changing reduction order can alter the
compulsory cut and must be charged using the
[weight and state tradeoff](SERVICE.md#a-tradeoff-across-weight-and-accumulator-orders).

## Exact early records for monotone late requantization

Let an integer accumulation $x$ lie in $[a,b]\cap\mathbb Z$
when it must be written to a retained record. At the receiver
it is combined with a later integer contribution
$z\in[c,d]\cap\mathbb Z$. The required output is $Q(x+z)$,
where $Q$ is an integer nondecreasing function such as a
saturating quantizer. Assume every pair in the product of
the two ranges is legal. The encoder sees $x$ and the
guaranteed late range, and the decoder sees the record and
$z$. There is no replay of $x$. Define the threshold set
$D=\{t: Q(t)\ne Q(t-1)\}$, limited to thresholds that
can affect the legal input pairs.

An edge between $x$ and $x+1$ can be merged in the record
exactly when no shifted threshold distinguishes them.
In particular, write
$$
E=[a,b-1]\cap\mathbb Z\;\cap\!
  \bigcup_{t\in D}[t-1-d,t-1-c].
$$
Then the minimum number of record labels is $1+|E|$.
For any $x\in E$ there is a feasible $z$ with
$Q(x+z)\ne Q(x+1+z)$. The monotone receiver then
distinguishes every pair of earlier values on opposite
sides of that edge at the same $z$. If a run has no such
edge, every adjacent pair in it gives the same answer for
all $z$, and hence the whole run can share a label.
These runs partition the legal domain. Encode the run
index and decode using any fixed representative before
adding the revealed $z$. This uses
$\lceil\log_2(1+|E|)\rceil$ bits with a fixed-width field.
It is an exact equality of receiver outputs, with no error
budget inferred from data. If several monotone receiver
modes are still possible at encoding, take the union of
their distinguishing edges using each mode's own late range.
The same proof assumes that the declared mode and late
operand possibilities are valid for each earlier $x$.

For an integer clamp $Q(u)=\min(H,\max(L,u))$ with $H>L$,
the distinguishing edges form a single interval from $L-d$
through $H-1-c$ before intersection with the input domain.
An implementing record can clamp $x$ to
$[L-d,H-c]$ and encode the result as an offset within
the reachable image of this early clamp. This early clamp
requires only comparisons and a fixed offset. The rule
also shows why a later unsigned saturation cannot justify
a narrow record if the late contribution may cancel a
large part of the earlier value.

### A quotient and residue implementation

Take $x\in[0,65535]$ and
$Q(u)=\min(255,\max(0,\lfloor u/256\rfloor))$. This
is a 16-bit intermediate with a saturating 8-bit receiver.
Let $z\in[0,\ell-1]$ for $1\le\ell\le256$. Thresholds
are spaced 256 apart, and each covers $\ell$ distinct
adjacent edges inside the valid domain. There are exactly
$255\ell+1$ labels. More generally, for $J$ equally
spaced thresholds at spacing $s$, if their shifted
intervals lie entirely inside $[a,b-1]$, the interval union
has length $\ell+(J-1)\min(s,\ell)$ in integer points.
Thus late uncertainty can erase the anticipated reduction
in retained precision even though it does not change the
width of the final result.

| Late range size $\ell$ | Exact record labels | Fixed bits per lane |
|---:|---:|---:|
| 1 | 256 | 8 |
| 4 | 1,021 | 10 |
| 16 | 4,081 | 12 |
| 256 | 65,281 | 16 |

There is a direct implementation when $\ell$ is a power
of two. Split $x$ into its high byte $k=\lfloor x/256\rfloor$
and low byte $r=x\bmod256$. For $k<255$ store $k$ and
$j=\max(0,r-(256-\ell))$. For $k=255$ use $j=0$.
There are $\ell$ tag values per nonsaturated high byte.
After receiving $z$ the output code is
$$
k+\boldsymbol{1}\{k<255\text{ and }z\ge \ell-j\}.
$$
Indeed, the tag-zero residues cannot cross their next
threshold. A nonzero tag retains the exact distance needed
by the threshold comparison. The stored high byte and
$\log_2\ell$ tag bits attain the minimum fixed width.
No add or clamp on the original 16-bit operand is needed
after storage. Exact semantics still require the declared
range and receiver definition, including the direction of
rounding and the absence of intermediate wrapping.

The encoder uses extraction, comparison and subtraction;
the decoder uses a comparison and a bounded increment.
This provides a candidate for a low-cost ISA mode on an
exact integer path. A dynamic mode needs a late-range
certificate before the producer discards $x$, and a full
record or replay route when that certificate is not
available. Measure the value against the next legal
representation width. For example, ten effective bits
may occupy a 16-bit slot unless lanes can be packed
without consuming the saved service. Readout, packing,
metadata, fallback and additional consumers belong in
the same physical witness as the width reduction.

### A format guarantee can replace a narrow late range

For the floor quantizer with step $s$, take a finite late
support $Z\subset\mathbb Z$ and define its set of residues
$R=\{z\bmod s:z\in Z\}$. A large interval containing $Z$
may give a loose bound on the number of records. For the
unclipped quantizer $Q(u)=\lfloor u/s\rfloor$, an edge
between $x$ and $x+1$ is distinguishable precisely when
$x\equiv -1-r\pmod{s}$ for some $r\in R$. This follows
by translating the periodic threshold set by each admissible
$z$. For $x\in[0,ns-1]\cap\mathbb Z$ the exact label count is
$$
n|R|+1-\boldsymbol{1}\{0\in R\}.
$$
Each residue class appears $n$ times in $[0,ns-1]$; the
candidate edge at $ns-1$ is excluded, and would have
qualified exactly when $0\in R$. With saturation, use
only shifted thresholds in the unclipped region. The
subtracted or merged outer classes are accounted for by
the same edge-union rule.

When $0\in R$, split $x=ks+r_x$ with $0\le r_x<s$.
Each nonsaturated bin is partitioned at the residues
$s-r$ for nonzero $r\in R$. The ordinal of its residue
class, together with $k$, is enough to reconstruct the
carry after the actual $z$ arrives. The decoder compares the
class to the boundary for the now-known $z\bmod s$.
For general $R$ this can require a lookup or comparisons.
A cheaper important case is a congruence guarantee
$z\in r_0+g\mathbb Z$ for a known divisor $g$ of $s$.
Absorb the known offset $r_0$ into $x$ and retain
$\lfloor(x+r_0)/g\rfloor$. For $z=r_0+gv$,
$$
\left\lfloor\frac{x+z}{s}\right\rfloor
 =\left\lfloor
     \frac{\lfloor(x+r_0)/g\rfloor+v}{s/g}
   \right\rfloor .
$$
The discarded residue is nonnegative and smaller than
$g$, so it cannot change the final floor after the integer
addition. The identity also holds for negative $x+r_0$
and $v$, using mathematical floor. Subsequent code
saturation preserves the equality. With $g$ a power of
two, a floor right shift and an offset implement this
reduction. Its range and any offset arithmetic still have
to fit their declared physical fields.

**Same extrema, different minimum memory.** For the
previous 16-bit intermediate and saturating 8-bit floor
quantizer, take $s=256$. If $z\in\{0,256,\ldots,65280\}$,
the high byte alone suffices. The optimum is exactly eight
bits because $z=0$ alone can yield all 256 distinct output
codes. If $z$ instead fills the interval $[0,65280]$,
the last threshold alone distinguishes every adjacent
edge from 0 to 65,279. Values above it are already
saturated for all $z$. The optimum is then 65,281
labels, or sixteen bits. The two supports have the same
minimum and maximum. At 128 independent lanes, an
8-bit field instead of a 16-bit field changes a fixed
record from 256 B to 128 B before tags or framing.
The result holds only for the specified receiver and
guaranteed support.

A matrix-to-vector interface can sometimes establish
the congruence without scanning value ranges. In a common
integer unit, write the late contribution as
$z=r_0+\sum_i m_i a_i w_i$, where the centered activation
and weight codes $a_i,w_i$ are integers and each $m_i$
converts its product to the integer unit of the receiver.
Then $g=\gcd(s,m_1,\ldots,m_k)$ divides every term.
The format and metadata can certify $g$ before late
values arrive, even when their magnitude is large. Bias
or zero-point terms must be included in the conversion
or the known offset. Intermediate rounding and rescaling
need their own congruence proof. If the multiplier
information is not known before writing, the compressed
record cannot be assumed safe.

The nominal step is insufficient for
round-to-nearest with ties to even. For example let
$Q(u)=\operatorname{roundEven}(u/2)$. At $z=0$, inputs
$x=0$ and $x=1$ both give code zero. At $z=2$ they give
one and two, even though both late operands are
multiples of the nominal step. A shift by one step can
change the parity used in a tie. Translation by two
steps preserves that parity for the unsaturated quantizer.
A comparable guarantee must use its actual period,
include the relevant tie information, or establish that
no tie is reachable. Alignment of scales does not by
itself justify dropping the residue.

## Composing exact records through monotone stages

At cut $t$ let the authoritative scalar state be an integer
$x_t$ in a finite interval $I_t$. A subsequent operation
observes a control or contribution $z$ in a known set $Z_t$
and makes the update
$$
x_{t+1}=F_t(x_t,z), \qquad o_t=G_t(x_t,z).
$$
The output $o_t$ can be a tuple of emissions to different
readers, or it can be empty. Every legal choice of $z$ is
available for every state at this cut, and every updated
value lies in $I_{t+1}$. For a fixed $z$, $F_t$ is
nondecreasing in $x_t$ and each coordinate of $G_t$ is
nondecreasing. All specified emissions must be reproduced
exactly. The endpoint receiver can be treated as the last
emission with no subsequent state. The sequence of $z$
values is observed only at its specified update events.

Let $E_t$ be the set of adjacent edges at which the state
at cut $t$ must be distinguished for at least one future
continuation. Set the edge set after the final emission
to empty and pull it backwards. An edge $(x,x+1)$ in
$I_t$ belongs to $E_t$ if there exists $z\in Z_t$ such
that either
$$
G_t(x,z)\ne G_t(x+1,z)
$$
or the interval of adjacent edges between $F_t(x,z)$
and $F_t(x+1,z)$ intersects $E_{t+1}$.
The second test is empty when both updated values agree.
This recurrence treats an output to another branch as
an obligation at its actual emission time. Moving that
obligation later is a change to the model.

For any fixed continuation each emitted coordinate is a
monotone function of the current state. Therefore any
edge witnessed by that continuation also separates all
pairs on opposite sides of the edge. Adjacent states
with no distinguishing edge agree for every continuation.
The equivalence classes are exactly the contiguous runs
separated by $E_t$, and $1+|E_t|$ labels are necessary
and sufficient. A joint sequential implementation exists
at these dimensions: once $z$ arrives, apply the step to
a fixed representative of the current run. All states in
that run yield the same $G_t$ and an updated state in
the same next run, by the recurrence. Emit the prescribed
outputs and keep that next label. This proves closure
across the cuts. It specializes the established notion of
[compatible state reduction](../../literature/papers/1993-kam-exact-state-minimization.md)
to intervals and explicit propagated boundaries. It does
not assume that a general quotient is cheap to update or
that each individual emission's code suffices for the
rest of the graph.

For every fixed $z$, each future boundary pulls back
through a monotone $F_t$ to at most one current boundary.
Different future $z$ values can nevertheless produce
disjoint boundaries. For example start with an integer
$x_0\in[0,2^T]$ and add $z_t\in\{0,2^t\}$ at each stage
$t=0,\ldots,T-1$. Emit just the final bit
$\boldsymbol{1}\{x_T\ge2^T\}$. All $2^T$ shifts from
zero through $2^T-1$ can occur. The pulled-back thresholds
are precisely $1,\ldots,2^T$. The initial record has
$2^T+1$ distinct classes and needs $T+1$ bits, although
each update sees one bit and the final receiver emits
just one. A coincident threshold set or a common lattice
can give a much smaller implementation. A final small
alphabet alone provides no such guarantee.

### Quotient updates without reconstructing the residue

One simple physical candidate stores only
$q=\lfloor x/g\rfloor$ for an integer $g\ge1$.
For an observed update $F(x)=ax+b$ with integer $a\ge0$,
suppose the next field stores $\lfloor F(x)/h\rfloor$
for an integer $h\ge1$. On a complete current cell
$x=gq+r$, $0\le r\le g-1$, the exact next code is
determined by $q$ if and only if
$$
\bigl((agq+b)\bmod h\bigr)+a(g-1)<h.
$$
The arithmetic residue is in $[0,h-1]$.
To prove the test, compare the earliest value in the
cell with the latest. They fall in the same next cell
exactly when the added range does not cross its upper
boundary. If the reachable current cell is truncated,
use its actual extreme residues. If the next output
saturates, one may also prove the full reachable range
maps to the same clipped code even across a quotient
boundary. A distinct emitted output requires its own
test at that event.

Under the guard the next label is
$\lfloor(agq+b)/h\rfloor$. For $a>0$, a sufficient
condition independent of $q$ is that $ag$ divides both
$h$ and $b$. The base term's residue is then a multiple
of $ag$ and the remaining uncertainty is strictly less
than $ag$. Write $h=agv$ and $b=agu$; the update becomes
$\lfloor(q+u)/v\rfloor$. In particular aligned additions
can keep the same quantum with a single integer add.
When the relevant quanta are powers of two, shifts and
adds can implement the guarded chain without access to
the discarded residue. The dependency on the next scale
matters: with $g=h=4$, $a=2$ and $b=0$, inputs $0$ and
$3$ share an early label but map to different next labels.
Even zero bias is insufficient in that example.

This establishes a useful scope for a format-aware
vector stage: exact updates are possible when every mode
and every still-live output respects the cell boundary,
or when the stored refinement includes the crossed
boundaries. It requires the control facts in time, an
integer range certificate and a priced implementation of
the guard or an invariant replacing it. The theorem does
not apply to an arbitrary tensor join by treating other
independent coordinates as known controls. In particular
a correlated observation can itself convey the old value;
then the common-continuation assumption and the exact
equivalence must be changed.

## Late receiver phases from MX element encodings

The [OCP MX formats](../../literature/papers/2023-ocp-microscaling-specification.md#finite-element-support-and-receiver-phases-refreshed-2026-12-21)
give a useful certificate when the late operand is a
decoded finite element of a microscaled block. Let $f$
be the number of element fraction bits, and let $\delta$
be its minimum positive subnormal value. For E2M1, E4M3
and E5M2, $\delta$ is respectively $2^{-1}$, $2^{-9}$
and $2^{-16}$. Relative to $\delta$, every finite nonzero
element is a signed odd integer less than $2^{f+1}$ times
a nonnegative power of two. This follows by stripping
powers of two from its significand. All positive odd
integers less than $2^{f+1}$ actually occur in this unit:
the subnormals cover the lower integers and the smallest
normal binade covers the upper ones.

Suppose the finite shared scale is $2^E$, and before
encoding the earlier operand the writer knows a lower
bound $E_{\min}$ but does not know the actual exponent.
Choose the common integer unit $\delta2^{E_{\min}}$.
An exact late element in that unit has the form zero
or $\pm o2^j$ with odd $1\le o<2^{f+1}$ and $j\ge0$.
This guarantee uses the format and the admitted scale
interval. It requires no per-element extrema. It assumes
the path actually supplies this decoded value in the
common unit without intermediate rounding or overflow.
If smaller scale exponents can occur, that integer unit
does not describe all late elements.

Let the receiver floor-quantize the exact sum with step
$2^b$ in that unit. The number of possible late residues
is bounded by
$$
K_{\rm phase}
 =1+\sum_{\ell=1}^{b}\min(2^{\ell-1},2^{f+1})
 =\begin{cases}
 2^b,&b\le f+2,\\
 2^{f+1}(b-f),&b>f+2.
 \end{cases}
$$
For the count, the zero residue is one separate choice.
At valuation $j<b$ the odd factor is reduced modulo
$2^{\ell}$ with $\ell=b-j$. Its positive and negative
values fill all odd residues for $\ell\le f+2$.
For larger moduli the two signed lists are disjoint and
have $2^{f+1}$ distinct members together. Contributions
from different valuations cannot coincide. The bound is
exact for the full finite codebook if all shared
exponents $E_{\min},\ldots,E_{\min}+b-1$ are admissible.
The base odd significands with these scales attain each
listed residue. An implementation with narrower legal
scale or input support can use a smaller union.

For example, let the earlier operand occupy 256 periods
of a floor receiver with step 256. Assume no saturation
of the final code and all declared late values feasible.
The [phase-count result](#a-format-guarantee-can-replace-a-narrow-late-range)
then gives 256 times the residue count in exact early
labels, since zero is among the phases.

| Late element format | Residues modulo 256 | Early fixed bits per lane | 128-lane payload before alignment |
|---|---:|---:|---:|
| MXFP4 E2M1 | 28 | 13 | 208 B |
| MXFP8 E5M2 | 48 | 14 | 224 B |
| MXFP8 E4M3 | 80 | 15 | 240 B |
| All residues possible | 256 | 16 | 256 B |

At 32 B transfer granularity these payloads use seven,
seven, eight and eight slots, respectively, before
any header. Thus not every exact numerical improvement
moves a physical threshold. The elementary encoder
stores the quotient and the index of the residue
interval defined by the declared phase set. The decoder
compares that index with the boundary selected by
the actual late residue. This gives a small fixed
mapping for a fixed format and step, but its lookup
or comparisons must be priced under the target
producer rate. A known exponent much larger than
$E_{\min}$ can reduce the residue set further, potentially
to zero alone if the quantum divides every admitted
late element.

**The guarantee can disappear inside a matrix path.**
A sum of independently scaled elements need not retain
the odd significand set of any one element. For example
with step 256, every residue has a base-four expansion
with four digits. Each contribution $d_j4^j$ at
$j=0,1,2,3$ with $d_j\in\{0,1,2,3\}$ is a legal
MXFP4 value in the common integer unit using exponent
$E_{\min}+2j$ and one of the corresponding element
codes. Four independent terms can therefore realize
all 256 residues, even though each term's admitted
phase set has only 28. This is a finite arithmetic
counterexample to applying an element certificate to
the aggregate of separately scaled blocks. A late
GEMM result or a multi-branch join needs a composed
support or another proved invariant. The floor result
also cannot replace the actual tie rule of a hardware
requantizer.

### A matrix accumulator needs a different phase certificate

Use a common integer unit in which a late dot product
before rounding is
$$
z=\sum_g 2^{e_g}\sum_j w_{gj}a_{gj}.
$$
Here $g$ indexes scaling blocks, $e_g\ge0$ is their
combined scale shift, and $a_{gj},w_{gj}$ are integer
element codes in their respective finest element
units. The weights are fixed. Let $\nu_2(w)$ count
trailing zero bits of the magnitude of a nonzero
integer $w$, and put $\nu_2(0)=+\infty$. Store or
derive the weight statistic
$$
t_g=\min_j\nu_2(w_{gj}).
$$
Every late result is divisible by $2^h$ for
$h=\min_g(e_g+t_g)$. With unseen activation scales,
replace $e_g$ by any certified lower bound available
before the earlier operand must be written. A known
bias can be carried as an offset; an unknown additive
term needs its own guarantee. All-zero blocks can be
excluded from the minimum by a known zero flag.

For exact accumulation and independently reachable
activation codes containing zero and one, the largest
guaranteed common dyadic divisor is exactly $2^h$ for
the fixed exponents. Every term is divisible by it.
For the converse, set all activation codes to zero
except one whose coefficient attains the minimum.
The resulting integer has trailing-zero count $h$.
This shows the distinction between a certificate
calculated from weights and scales and a prediction
about which values inference happens to produce.
The proof of tightness uses reachable independent
codes under the given scale metadata. If scale
selection constrains the activation support, the
lower guarantee still holds but its converse must be
checked on that support.

**One fixed MXFP4 dot can already fill a residue set.**
In the finest E2M1 element unit $1/2$, the integer
code values include 0, 1 and 12. In one 32-term
block with a common product shift of zero, fix 21
weights at code 12 and eleven at code 1. Restrict
activation codes to zero and one. For each integer
$0\le r\le255$, set $\lfloor r/12\rfloor$ of the
first activation codes to one and $r\bmod12$ of
the last codes to one. The exact dot gives $r$.
This uses one fixed weight block and one scale pair,
so a large union over scale choices is not necessary
to realize all phases modulo 256. Scaling the same
construction by $2^h$ with $0\le h\le8$ fills the
entire allowed multiple-of-$2^h$ subgroup of residues
modulo 256. Thus the divisibility certificate can be
sharp even for the full receiver phase set.

**Rounding and exact kernel semantics.** If the
numerical reference is the existing binary floating
accumulation, preservation of a dyadic lattice is
weaker than exact evaluation of the real dot. An
in-range value on a lattice $2^h\mathbb Z$ rounds
to another point of that lattice in a binary format
with the ordinary normal and subnormal grids.
Indeed, a value already represented is unchanged.
Otherwise consider the two representable neighbors
at the rounding interval. Their spacing is a power
of two, and both are multiples of that spacing.
If the spacing is no wider than $2^h$, no point of
$2^h\mathbb Z$ lies in its interior. If the spacing
is wider, both endpoints already lie in
$2^h\mathbb Z$. The argument includes rounding near
zero and at a change of binade. It excludes overflow
and conversion rules with unrelated saturation
endpoints or dynamic rescaling. This closure can be
applied after each ordinary floating add or fused
product and add whose exact input to rounding is
on the common lattice. It does not imply equality
between different reduction orders or equality with
the unrounded sum.

A separate sufficient exactness check for an FP32
accumulation is that every product and partial sum
in the integer lattice has magnitude at most
$2^{24}$ in lattice units and that the scaled
values have no overflow and any subnormal values are exactly
representable. For example, an
absolute sum bound in those units can be computed
by summing the magnitude bounds of all terms in
advance. It certifies any order covered by that
bound. A block algorithm that first rounds partials
in another scale or uses a non-binary coefficient
needs a fresh lattice check, even if its final
error is empirically small.

At a floor receiver with step 256, a guaranteed
$h=4$ and zero offset leave just sixteen possible
late phases. A 16-bit early integer spanning 256
receiver periods can then use exactly twelve
record bits when the support fills those phases.
The per-lane record uses a simple right shift in
the common integer unit. Across 128 lanes, twelve
packed bits per value give 192 B instead of
256 B before framing. The early controller can
compute the certificate from weight metadata and
available scale bounds. It still pays to deliver
those facts and to pack or decode the field.
With a 16-bit-only slot layout the same certificate
has no guaranteed capacity benefit. If the late
receiver uses ties to even, the congruence must
also protect its tie case as established above.

## Sparse early residue service for a dense matrix result

Let the later vector contribution be $y=Wa$ in a common
integer unit. The weight and scale coefficients in $W$
are fixed at the early decision. To predict $y\bmod 2^k$
exactly, only columns nonzero modulo $2^k$ matter. Define
$$
t_j=\min_i\{k,\nu_2(W_{ij})\}.
$$
For column $j$ the low $k-t_j$ bits of $a_j$ are
sufficient. Higher bits multiply every coefficient to
a multiple of $2^k$. This input information is also
necessary for the exact residue vector on independent
full activation supports: fix the other inputs, and
inspect an output in which the coefficient attains the
minimum valuation. Two different residues of $a_j$
modulo $2^{k-t_j}$ give different residues there.
The result concerns required information. A pre-existing
derived signal that exposes it can replace a separate
read of the activation itself.

The minimum fixed-size metadata for publishing the whole
residue vector can be less than the sum of its row
widths. Over $\mathbb Z/2^k\mathbb Z$, form a diagonal
matrix equivalent to $W$ by invertible row and column
operations. One can choose a nonzero entry of minimum
valuation $t$ as a pivot, multiply its odd factor away
by a unit, then clear the column and row using the
divisibility of all other entries by $2^t$. Repeat on
the remaining block. If the nonzero diagonal entries
are $2^{t_1'},\ldots,2^{t_r'}$, the image cardinality
on a full independent residue domain is
$$
|\operatorname{im}W|=
2^{\sum_{j=1}^r(k-t_j')}.
$$
Indeed, the invertible coordinate changes preserve
image cardinality, and the diagonal map produces
$2^{k-t_j'}$ values in output coordinate $j$. Ranking
the image gives a matching abstract header size.
The coordinate transforms used to compute and decode
such a header have their own cost. A structured,
sparse realization is preferable when the claim is
about fast generation or a small hardware path.
For a restricted activation alphabet, the exact
image cardinality may decrease. Predicting the whole
residue vector is also a stronger obligation than
predicting a particular receiver's code.

### A shared four-bit observation reduces a 128-lane record

Let all 128 later lanes be of the form
$y_i=16b_i+a_0$, where $a_0\in[0,15]$ is shared and
$b_i$ is the output of a dense integer map on other
activations. A concrete instance is
$b_i=a_{\pi(i)}+2\sum_{j=1}^{127}a_j$ with independent
$a_j\in[0,15]$ and a fixed map $\pi$ from the 128
output lanes to the 127 private inputs. Together with
$a_0$ this gives 128 source columns and 128 output lanes.
The matrix is dense but has only one active column
modulo 16. The same four-bit value of $a_0$ determines
all its residues modulo 16. The integers used as
operands are exactly representable in BF16, and the
products and intermediate sums fit exact FP32 or INT32
evaluation.

The earlier matrix result has independent lanes
$x_i\in[0,65520]$, and the required vector receiver
is the exact floor of $(x_i+y_i)/256$. Without an
early observation, every lane's late contribution
covers every phase modulo 256: set the other dense
inputs to zero so that $b_i=3a_{\pi(i)}$ traverses every
residue modulo 16, and vary $a_0$. Every adjacent
pair of earlier scalar values can then be
distinguished. Even a joint record must distinguish
all $65{,}521^{128}$ possible early vectors. To see
this, choose a lane on which two histories differ
and use a common late activation assignment that
witnesses their different outputs on that lane.
The early records exceed 240 B in total and
therefore need at least eight 32 B writes. A
16-bit per-lane representation attains eight.

If the shared four-bit $a_0$ is visible before the
checkpoint, use one transmitted value and write
$$
q_i=\left\lfloor\frac{x_i+a_0}{16}\right\rfloor.
$$
Every $q_i$ fits in twelve bits because
$x_i+a_0\le65535$. The receiver later gets $y_i$
and computes
$$
\left\lfloor\frac{q_i+\lfloor y_i/16\rfloor}{16}\right\rfloor
=\left\lfloor\frac{x_i+y_i}{256}\right\rfloor.
$$
In this path the early nibble need not survive
with the checkpoint. Its offset is absorbed in $q_i$,
and the late $y_i$ gives the quotient independently.
All 4,096 values of each $q_i$ are reachable for
every fixed $a_0$. The $b_i$ residues make them
distinguishable by a common continuation argument,
so the resulting fixed-width record is tight.
It is 192 B, or six 32 B writes. If the early
nibble occupies one additional 32 B transaction
on the same link, the route uses seven transactions
in this accounting rather than eight. It still
needs the early nibble capture, add-and-shift packing,
its source access and separate readout service.

This is exact when the late calculation follows
the integer recurrence. A homogeneous dyadic
lattice is preserved by finite binary rounding,
as shown in the previous section. A nonzero
residue generally is not. FP32 rounding of the
exact integer $2^{24}+1$ to nearest even gives
$2^{24}$ and changes its parity. To use the early
projection with a rounded late matrix result,
prove preservation of the specified residue or
exactness of the relevant operations. The
substantial saving in the example comes from one
shared activation already being observable, rather
than an additional dense matrix multiplication or
inspection of the hidden late inputs.

## When different scales can share one paired plane issue

For an output lane \(j\), let integer activation
words from planes \(a,b\) retain their codes.
Let \(w_{p,j,k}\) be the fixed integer
weight words and \(s_{p,j}>0\) the represented
product scale for plane \(p\), including
its activation and weight scales. The
[paired Winograd inverse](COMPOSITION.md#combining-independent-winograd-planes-in-a-wider-k-issue)
requires the signed sum of the two scaled
plane products. One ordinary signed integer
issue with one final scale \(\alpha_j\)
can implement it exactly for arbitrary
activation codes only if the concatenated
signed effective coefficients are expressible
in the form \(\alpha_j w'_{j,k}\).
This follows by testing input vectors with
one nonzero coordinate. Assume the effective
coefficients are nonzero in at least one plane,
dyadic, and the transformed RHS limit is
symmetric \(|w'_{j,k}|\le L\).

Precompute, for each plane and lane,
\(M_{p,j}=\max_k|w_{p,j,k}|\)
and \(g_{p,j}=\gcd_k|w_{p,j,k}|\).
Let \(g_j\) be the greatest common
dyadic unit dividing both
\(s_{a,j}g_{a,j}\) and \(s_{b,j}g_{b,j}\)
into integers, ignoring zero operands.
This unit can be computed by putting
the two dyadics over a common power-of-two
denominator and taking their integer gcd.
If any positive dyadic final scale is
allowed, fusion is possible exactly when
\[
  \max_{p\in\{a,b\}} s_{p,j} M_{p,j}
     \le L g_j .
\]
The effective coefficient vector divided
by \(g_j\) is primitive. Any scale giving
integral coefficients must divide its gcd
by an integer factor, by the integer
linear combination expressing that gcd.
Thus no other scale can give smaller
integer magnitudes. If the hardware
requires a power-of-two final scale,
use the largest power of two dividing
both generators instead. One zero plane
can be omitted; if both are zero no
paired product is required. This test
does not price weight rewriting, and
competitive alternatives can change
activation codes or retain separate
scaled accumulators.

For power-of-two product scales with
at least one odd weight in each
nonzero plane and lane, there is a
simple early admission test. Let the
activation exponents be \(e_a,e_b\)
and static weight exponents be
\(f_{a,j},f_{b,j}\). Define
\(h_{p,j}=\lfloor\log_2(L/M_{p,j})\rfloor\)
on lanes whose raw masses fit. The
larger product exponent is aligned
to the smaller by a left shift in its
corresponding weight words. The lane
passes exactly when
\[
 -h_{b,j}\le(e_a-e_b)+(f_{a,j}-f_{b,j})\le h_{a,j}.
\]
Intersect these intervals over lanes,
after shifting them by the static
exponent differences. One comparison
of \(e_a-e_b\) with the resulting two
endpoints then decides this pair across
the tile. Lanes with only one nonzero
plane are checked separately without a
relative-shift constraint. For example,
if both maxima are 63, both gcds are
odd and the operand limit is 127, an
exponent difference of one fits
whereas two does not. No additional
matrix product is needed to evaluate
that admission flag.

For a three-plane group with inverse
relation \(-v_0+v_1+v_3=0\), any two
compatible pair edges forming a spanning
tree can be used. Choose the coefficient
signs in each edge form to annihilate
the same relation vector. The two
returned forms are independent and
span the needed two-dimensional row
space. Thus one rejected pair need
not force refusal of the entire group.
If fewer than two edges pass, splitting
into separate issues is a safe fallback
at the original contract, but must be
priced against the deadline. The new
tree may change the inverse updates
and need a different priced schedule
from the [13-tick example](ARCHITECTURE.md#a-conditional-thirteen-tick-paired-plane-calendar).

[VS-Quant](../../literature/papers/2021-dai-vs-quant.md)
already gives runtime per-vector scales
and applies scales after reduced products.
The point here is when two differently
scaled products can legally become one
return before that rescale. The
[Wan precision frontier](https://github.com/Vokerlee/tensor-inference-experiments/blob/c4e17f5571b5ed7ef6b08d2a122aa50a698d7033/reports/statistics/2026-12-20-wan-fp8-precision-frontier/README.md)
shows on a different operator why
serialized rescale and matching RHS
delivery can consume an oracle margin.
It does not establish pair availability
for the spatial Winograd formats.
The exponent comparison is only
actionable when the scale headers arrive
before paired weights or issue are
committed and when the returned lane
scale can be applied on the inverse
path with a proved finite-word budget.

## Choosing dynamic exponents for exact paired issue

The [pair scale test](#when-different-scales-can-share-one-paired-plane-issue)
can be used constructively before activation codes
are formed. Consider a fixed group of transformed
planes, each to be quantized by round-to-nearest
with a power-of-two step \(2^{e_p}\). Prepare
static intervals on exponent differences for
every pair that will share an exact issue.
For each plane, an already available
range certificate \(|x_{p,k}|\le A_p\)
gives an integer lower bound \(\ell_p\)
on its exponent: \(A_p\le L_A 2^{e_p}\)
suffices to avoid saturation for a
symmetric code limit \(L_A\).
Include the hardware floor in \(\ell_p\)
and handle identically zero planes
separately. Upper exponent limits may
come from representability or a
downstream error allowance.

Write the pair and format constraints
as directed inequalities
\(e_v\ge e_u+c_{uv}\). An upper bound
on a difference is the corresponding
lower bound in the opposite direction.
For a fixed pairing, if a directed cycle
has positive total \(c\), no exponent
assignment can satisfy the constraints.
Otherwise precompute the longest-path
values \(D_{uv}\), with zero diagonal
and absent paths contributing nothing
to the maximum. At runtime select
\[
  e_v^* = \max_{u:u\leadsto v}(\ell_u+D_{uv}).
\]
Every feasible assignment obeys this
bound by chaining inequalities from
each lower endpoint. Conversely the
longest-path inequalities ensure
\(e_v^*\ge e_u^*+c_{uv}\) and
\(e_v^*\ge\ell_v\), so this is the
componentwise finest feasible scale
vector. Any upper bound is satisfiable
exactly when this vector passes it.
The compiler can calculate \(D\) for
each supported pairing. Runtime for
a triple uses small integer additions,
maxima and comparisons plus the required
range publication. No matrix product
is used to calculate the exponent plan.

This also minimizes any coordinatewise
nondecreasing error certificate over
the feasible exponents in that pairing.
For example, the no-saturation local
quantization error is bounded by
\(2^{e_p-1}\), and propagating it by the
absolute fixed plane weights and inverse
coefficients yields a monotone absolute
output bound. A relative contract needs
a justified lower bound on the reference
scale, or a more precise joint check.
The construction does not minimize the
realized error of an individual input,
nor does it claim tightness of a
triangle-inequality bound.

For an example, suppose a triple uses
a path of pairs with allowed exponent
difference at most one on both edges.
The three range bounds require
\(\ell=(0,3,0)\), with upper limits
\(u=(2,3,2)\).
Quantizing each plane at its range-only
minimum violates pair compatibility;
forcing a single common exponent of
three violates the two endpoint
precision limits. The selected vector
\((2,3,2)\) satisfies every bound.
This demonstrates a decision that
independent per-plane scaling and a
single shared scale both miss.
When several tree layouts are
available, compute the closure for
each, discard those failing the
certificate and rank the survivors
by the paid route. If no fused plan
passes, the wide or separately
scaled fallback must be available
within the same declared deadlines.

Numerical correctness has two steps:
the chosen per-plane quantizers meet
the declared error certificate, then
the paired issue exactly preserves
the resulting quantized reference.
The scales and selected weight shifts
must be committed before packing or
issuing the corresponding inputs.
If range measurement requires holding
all transformed planes past an early
corner deadline, the range is too late
for that schedule. A source may supply
a sound bound before the exact
transformed maximum, trading a coarser
exponent for timely issue. The
[periodic paired calendar](ARCHITECTURE.md#a-conditional-thirteen-tick-paired-plane-calendar)
still needs all chosen contexts and
its inverse updates on time.

## When scale alignment delays an otherwise ready output

In the
[exponent closure](#choosing-dynamic-exponents-for-exact-paired-issue)
the finest legal exponent of plane \(v\) can
depend on lower range bounds of planes that its
arithmetic does not yet read. Let \(E\) be
the planes whose codes must be committed
before the remaining ranges are known, and
let \(\mathcal U\) be the allowed set of
completed integer lower-bound vectors \(\ell\)
given the early observation. The pair graph
and its upper limits \(u\) are fixed.
Assume bounded range exponents and no
positive-weight constraint cycles. Define
\(\overline\ell_i=\sup_{\ell\in\mathcal U}\ell_i\)
and set
\[
  \overline e_v=\max_{i:i\leadsto v}
             (\overline\ell_i+D_{iv}).
\]
This is the supremum of the finest fully
informed exponent \(e_v^*(\ell)\) over
the remaining histories. The equality
holds without independence of source ranges
because a supremum commutes with the finite
maximum across individual path origins.

If any \(\overline e_v>u_v\), some allowed
history has no feasible exponent assignment
for the fixed pair graph and coordinatewise
caps. Otherwise, committing \(e_j=\overline e_j\)
for \(j\in E\) is the componentwise finest
robust early choice. Any viable commitment
must be at least that large at each early
plane, or one allowed history needs a
larger value. When the remaining ranges
arrive, close the constraints with the
frozen \(\overline e_j\) as additional
lower bounds:
\[
  e_v=\max\left(e_v^*(\ell),
       \max_{j\in E:\,j\leadsto v}(\overline e_j+D_{jv})
       \right).
\]
The result equals the frozen value for
every \(j\in E\), since \(\overline e\)
already satisfies all the difference
constraints. It is at most
\(\overline e_v\) at every node and hence
respects the caps. This exact result is
for a fixed topology and coordinatewise
limits. A joint nonlinear loss contract or
a choice of pair graph after disclosure may
require a different feasibility test.

For instance, take two scales with
\(|e_0-e_1|\le1\). Plane zero initially
has lower bound zero; the later plane's
lower bound can be zero or three.
The fully informed finest choice at
plane zero is zero or two. An early
commitment of zero cannot serve both.
If its cap is two, choosing two early
allows either late extension, including
an unnecessarily coarser early value
on the small-range branch. If instead
the late plane's upper range exponent
is known to be at most one, zero is
legal without waiting. The relevant
quantity is the late bound propagated
to the early vertex, not the mere
existence of a late plane.

In the spatial \(F(2\times2,3\times3)\)
lowering, each unscaled transformed
input value is a signed sum of four
known source positions when those
positions become available. Given
per-position certified intervals,
the sum of the signed endpoints gives
an outward early bound, tight under
independent position uncertainty.
This can use bounds on unread sources
but may produce coarser exponents than
the later exact maximum. The
[first corner's five-issue path](COMPOSITION.md#combining-independent-winograd-planes-in-a-wider-k-issue)
uses only its own spatial patch;
particular shared pair weights can
still connect its exponent constraints
to a later plane. The proof identifies
the latest information that needs to
be bounded without running that later
product first. If choosing a more
conservative exponent consumes the
error allowance, the lawful options
are a different prepared pairing,
earlier observation or an explicitly
priced fallback.

## Selecting the last plane partner after the early issue

A fixed pair graph can impose late scale
dependence on an otherwise ready output,
as in the [early exponent condition](#when-scale-alignment-delays-an-otherwise-ready-output).
For the triplet with \(v_1=v_0-v_3\), one
can instead fix only the first pairing.
Let \(p_0,p_1\) be exact scaled reductions
whose codes and scales are known early,
and \(p_3\) the late one. When the known
pair qualifies, issue \(X=p_0+p_1\).
The complete inverse contribution has
two equivalent realizations:
\[
\begin{aligned}
 v_0 X+v_3(p_3-p_1)
   &=v_0p_0+v_1p_1+v_3p_3,\\
 v_1 X+v_3(p_3+p_0)
   &=v_0p_0+v_1p_1+v_3p_3.
\end{aligned}
\]
Any receiver projection annihilating \(v_3\)
sees the same early output from \(X\)
under both realizations. That output does
not need to wait for the late scale.
The remaining issue can use the
pair with \(p_1\) or the pair with
\(p_0\) according to its exact
[scale compatibility](#when-different-scales-can-share-one-paired-plane-issue).
Under the independent-plane model and
a single two-plane late issue these
are the only two supports that can
suffice: the late issue must include
\(p_3\), and returning \(p_3\) alone
leaves \(p_1\) unresolved at fixed
\(X\). The coefficients of either
allowed pair are fixed up to common
scaling by the inverse relation.

With symmetric exponent-distance
allowance one, take early exponents
\(e_0=0,e_1=1\) and a late exponent
that may be \(-1\) or two. Both early
codes and the first issue can be fixed.
The negative late outcome can pair
only with plane zero and the larger
late outcome only with plane one.
Neither fixed late pair is robust.
The available late set is the union
of the two pair intervals. If the
late exponent is still selectable
within certified caps, compare that
union with the legal exponent range
instead of requiring its unconstrained
finest value. This computation
depends on actual represented scales.
It has no need to change already
quantized early codes.

There is a retention cost to the
choice. The early sum \(X\) must
remain available to the inverse
until the late basis is selected,
or enough equivalent projected
state must remain. If the inverse
already applied \(v_0X\) to the
unfinished output and later uses
the second realization, it needs
the correction \(-v_3X\).
A design can defer this update
for the unresolved output while
releasing the projection that
annihilates \(v_3\). This does
not imply that the early externally
visible scalar provides all of
the necessary intermediate state
when multiple triplets meet there.

There is also a concrete two-bank
constraint. The initial operands
\(p_0,p_1\) need opposite source
banks. To allow both later partners
with a **fixed** single-copy bank
for \(p_3\) would require the triangle
of edges \(\{0,1\},\{0,3\},\{1,3\}\),
which needs three banks. If the
late value has not yet been placed,
and its scale is known before that
placement, write it to the bank
opposite the selected partner.
Then both branches use the same
two banks, with no move of a
still-live source. Until the scale
is known, the producer may need
a holding register or allocation
for the ready value; that service
is part of the choice. If \(p_3\)
must be stored first, the repair
instead needs a bank copy, extra
port, extra cycle or narrower
set of legal outcomes. This
is the same distinction between
late knowledge before writing
and after writing exposed by the
[physical SANA address audit](SERVICE.md#the-same-command-list-can-hide-incompatible-address-histories),
with the scale header here giving
a candidate numerical source
for the decision. No issued path
is justified until its scale,
weight context and inverse state
fit the physical deadlines.

## When a horizontal summary fixes the transformed scale

In separable spatial Winograd, an output transform
plane is formed from two horizontal vectors
as \(z=a+b\) or \(z=a-b\), with the signs
determined by the row of \(B^{\mathsf T}\).
Let \(m_a=\lVert a\rVert_\infty\),
\(m_b=\lVert b\rVert_\infty\).
The two summaries give the certified interval
\[
  |m_a-m_b|\le \lVert z\rVert_\infty\le m_a+m_b .
\]
Stored minima and maxima can sharpen the
upper bound by combining appropriate signed
endpoints, since the maximum of
\(|x\mathbin{\pm}y|\) on a rectangle is at a
corner. The ordering of lanes can still
matter. With \(a=(m,-m)\), choices
\(b=(m,-m)\) and \(b=(-m,m)\)
have the same extrema, absolute maximum,
histogram and Euclidean norm. Yet
\(\lVert a-b\rVert_\infty\) is zero
or \(2m\). This obstruction does not
require unstable transforms or a learned
predictor failure. Per-subgroup extrema
can narrow uncertainty once their
memberships preserve some alignment.

Let the reference power-of-two scale be
the smallest admissible exponent \(e\)
with \(\lVert z\rVert_\infty\le L2^e\)
for a symmetric code limit \(L\),
with a declared minimum exponent and
a separate zero rule. If both endpoints
of a certified magnitude interval give
the same exponent, that interval already
determines the exact scale **before**
the full vertical max reduction. If
they disagree, the upper endpoint
permits a conservative exponent, but
the quantized codes may differ from
the independently scaled reference.
A fixed subset of already computed
vertical entries can raise the lower
endpoint. This is safe only while their
unobserved values remain covered by
the upper bound. An interval itself
does not determine the new output's
accuracy; the resulting scale must
pass the [downstream exponent caps
and pair checks](#choosing-dynamic-exponents-for-exact-paired-issue).

When the exact scale is required,
the late plane has an ownership cost
before its bank is selected. Use the
[two-plane-per-tick feeder](ARCHITECTURE.md#preparing-paired-operands-without-a-full-transform-each-tile)
with eight consecutive production
ticks in a 13-tick period. Let its
exact max, selection and write
path require \(\ell\) ticks during
which each completed raw plane
must remain accessible. Assume writes
can initially follow that maturity
cadence without another downstream
stall. If the completed uncompressed
vectors are staged instead of
recomputed, their exact maximum
in-flight count is
\[
  Q(\ell)=2\left(8\left\lfloor\ell/13\right\rfloor+
                        \min(8,\ell\bmod13)\right).
\]
This is the maximum production in
an \(\ell\)-tick sliding interval,
using same-tick retirement before
admission. For seven ticks it is
fourteen vectors, or 1,792 B
for 128-byte plane vectors.
Seven is a model parameter,
not an unconditional latency
of a circuit with seven max-tree
logic levels. If scale or layout
is available only after a committed
write, the physical comparison
instead includes that prior write
and any change of bank. Stalls
from the selected weight context
may increase the live interval.

One alternative is to keep the
already computed horizontal state
and recompute the vertical plane
after its scale is known. Doing
so for every plane adds sixteen
vector additions per tile. The
declared two-add-lane feeder then
needs at least twenty ticks of
add service, including its 24
steady preparation additions,
so full recomputation cannot fit
its 13-tick target on those same
lanes. A selective reread or
a separate transform resource
changes that comparison. The
early magnitude certificate
therefore has a specific resource
benefit only on planes whose
scale becomes decidable from
already available summaries before
the context or destination is
committed.

## When more extrema still cannot certify a whole corner

Suppose an observer knows the extrema of each
of two horizontal vectors \(a,b\) and must
bound \(\lVert a-b\rVert_\infty\).
The sharp interval given **only** those
extrema is
\[
  \max(|a_{\min}-b_{\min}|,|a_{\max}-b_{\max}|)
  \ \le\ \lVert a-b\rVert_\infty\ \le\
  \max(a_{\max}-b_{\min},b_{\max}-a_{\min}).
\]
The lower bound follows by evaluating each
pair of extrema at the coordinate where one
of the extrema occurs. It is attained at
aligned minimum and maximum endpoints
with no other restrictions on positions.
The upper bound is attained by placing
the appropriately opposed endpoints in one
coordinate. For one coordinate there is no
uncertainty. A sum uses the same argument
with \(-b\). Across independently placed
channel cohorts, taking the maximum over
cohort intervals gives the extrema
observer's sharp endpoints. This explains
why the [early bucket rule](#when-a-horizontal-summary-fixes-the-transformed-scale)
cannot always be sharpened through better
arithmetic on the same recorded extrema.
Dependencies or additional positional
information can narrow the class.

There is also a state lower bound for
exact scale queries before the later row
is known. Let the early vector have
\(k>0\) nonzero entries of a common
magnitude \(m\) among \(n\) positions.
The later row may be \(m\) at a
single disclosed index and zero elsewhere.
For the sum vector the maximum is
\(2m\) if the chosen index is contained
in the early support, and \(m\)
otherwise. Choose the code limit and
represented \(m\) so those magnitudes
require different exponent buckets.
Two distinct supports with the same
size must then give different early
records: a later singleton in their
symmetric difference distinguishes them.
An arbitrary exact early summary with
no other access to the first row
requires at least
\(\lceil\log_2\binom{n}{k}\rceil\) bits.
A support index attains this bound.
If histograms fix subgroup sizes,
replace the binomial by the product of
their binomials. This bound concerns
recovering the precise scale for every
allowed late query. Early conservative
scaling, rereading the raw vector or
restricting the late support changes
the contract or the available inputs.

The [archived Wan horizontal-window test](https://github.com/Vokerlee/tensor-inference-experiments/blob/3911c6533c81b7e552323b98a4d5b6ea4eaf9ce3/reports/statistics/2026-12-21-wan-horizontal-scale-bounds/README.md)
checks all nine planes used by the
earliest spatial corner on matched source
patches from two clips. It keeps C128
quantization groups fixed. Moving from one
pair of absolute maxima per horizontal
vector to signed extrema in groups of eight
increases exact certificates from
1,012 to 1,539 out of 4,608 individual
planes. The complete result stays at
92 of 512 corners in all four coarse
summary schemes. Thirty-two have
all-zero source; on nonzero sources
the complete coverage is 60 of 480.
One-channel values certify everything
and preserve positional information.
A conservative upper exponent in the
eight-channel case still differs from
the exact exponent on 1,480 plane
observations, up to three exponent
steps. That larger step can be legal
under a different downstream accuracy
contract. The experiment measures
neither this quality nor physical
round-trip timing. It shows why an
architecture decision must count
co-certification of the complete
issue group, not just individual
plane coverage.

## Aligning scale without changing the represented input

An already quantized operand block represents
\(c_i2^e\) with signed integer codes \(c_i\)
and symmetric limit \(L\). To change its
stored exponent to \(f\) exactly while
keeping that code width, the new codes
must equal \(c_i2^{e-f}\). For a nonzero
block, let \(M=\max_i |c_i|\) and let
\(t\) be the number of common trailing
zero bits of all nonzero magnitudes.
The entire set of legal exponents is
the integer interval
\[
  e-\left\lfloor\log_2(L/M)\right\rfloor
     \ \le f\le\ e+t,
\]
intersected with the format's admitted
exponents. Moving left in this interval
left-shifts the codes without overflow;
moving right right-shifts them without
losing a set bit. An identically zero
block admits all supported scales.
The two sufficient statistics are the
maximum magnitude and the trailing
zeros of the bitwise OR of magnitudes.
They can be accumulated during an
already-required code publication.

For exact pairing, give each plane this
interval and keep the previously derived
[weight-side scale constraints](#when-different-scales-can-share-one-paired-plane-issue).
Solving the
[exponent closure](#choosing-dynamic-exponents-for-exact-paired-issue)
with these intervals, rather than raw
range intervals, selects a representation
of the **same** quantized values.
For example, magnitude codes 64 and
126 can be written at one exponent
higher as 32 and 63, while codes 65
and 127 cannot move to that exponent
exactly. Changing code representation
does not by itself establish the
two-plane issue. The product reference
is preserved only if any weight-side
rebasing and returned scale satisfy the
matched arithmetic. A common solution
for all edges can use one code copy
per plane. Allowing different exact
representations of a reused plane can
increase compatibility, but adds a
read, on-the-fly shift or retained
copy to the service comparison.
If the bit statistic is available only
after already committing its codes,
charge the later rewrite or recoding.

There is also a sharp scalar bound
when a coarser scale is accepted
instead of preserving the exact
values. Let \(Q_e\) denote nearest
rounding to step \(2^e\) and assume
no saturation in either format.
For an integer exponent difference
\(f-e\ge1\),
\[
  |Q_f(x)-Q_e(x)|
    = \operatorname{dist}(Q_e(x),2^f\mathbb Z)
    \ \le 2^{f-1}.
\]
Each midpoint between adjacent coarse
codes lies on the fine lattice.
Rounding to the fine lattice cannot
cross a coarse midpoint strictly:
it can only land on that midpoint.
Consequently the directly rounded
coarse value is a nearest coarse
point to the fine result too. A
midpoint input attains the upper
bound. Coarsening from already rounded
codes can change the tie direction
compared with direct coarsening
from the raw value. This identity
does not assert equality of those
two signed errors. The distance is
nondecreasing as the permitted
dyadic lattice becomes coarser.

For a fixed receiving linear map,
compose the completed inverse and
any downstream linear weights before
assigning a coefficient to each
underlying quantized source word.
Then multiply its absolute coefficient
by the bound above and sum to get
a sufficient absolute error budget.
An exactly reencoded word has zero
contribution. A reused plane in a
paired reduction represents the same
source perturbation in both issues;
count it through the composed map,
not as independent uncertainty twice.
Rounding in the inverse, nonlinear
regions and relative reference scale
need their own enclosures. Hence a
conservative early scale can be
accepted when exact-bucket recovery
fails, but only relative to the
declared receiver and with the
scale change accounted in the
physical schedule.

## When a covering scale is already the only exact scale

Consider a symmetric signed \(b\)-bit code
with \(L=2^{b-1}-1\), nearest rounding
and the smallest supported power-of-two
step \(2^e\) covering a block maximum
\(A\). Take consecutive admissible
exponents and suppose \(e\) lies above
their floor. Minimality implies
\(A/2^e>L/2=2^{b-2}-1/2\).
The largest magnitude code is therefore
at least \(2^{b-2}\). Doubling that
code exceeds \(L\), which excludes
every finer step. At the format floor
finer steps are already unavailable.
Thus an exact move can only coarsen
the step, and an odd code anywhere
in a nonzero block rules out every
such move. If only a one-step move is
proposed, the replacement for the
general re-encoding statistics is an
OR of the low bits of the emitted codes.
This still comes after those bits
become available. A deliberately padded
reference scale uses a different rule.

The [archived Wan recoding replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/7ef1e70b1da06416e162b47e02bfcaa3e795e03b/reports/statistics/2026-12-21-wan-scale-recoding/README.md)
checks this condition after exact
spatial transformation and nearest-even
rounding in 128-channel groups.
Each of 4,320 nonzero plane blocks
contains an odd code. The other
288 come from all-zero source groups.
For a hypothetical one-step pairing
gap, 234 of 480 nonzero source corners
admit all four disjoint pairs, with or
without re-encoding. An exact common
step admits 19 and a three-step gap
admits 472. Per-clip and per-call
data are preserved. Rewriting the code
would add no compatible cases here
even if its service were free.

The architectural implication is
conditional. For a minimal covering
format on odd-containing code blocks,
an exact shifter cannot enlarge the
compatible scale set. An interface
would have to tolerate different
exponents, change its initial rounding
or code contract, or leave some
pairs separate. Archived gaps do not
establish that a particular hardware
interface or weight preparation
supports them.

## Exact error for dyadic rounders sharing one source

Let one source word have integer value
\(x\in[L,H]\) in a common lattice unit.
Several branches round that value
directly to steps \(2^k\), using
nearest-even rounding without saturation.
Write \(Q_k(x)\) for the returned value
in the source lattice. A fixed composed
linear reader has error
\[
          E(x)=\sum_k a_k(Q_k(x)-x),
\]
with coefficients from its branches.
Terms at a common step can be added
before analysis. Treating the errors in
this sum as independent ignores that
they share the same rounding bits.

For a nonnegative input, let \(b_j\)
be its bit of weight \(2^j\).
For \(k\ge1\), nearest-even rounds the
truncated quotient up exactly when
\(b_{k-1}=1\) and either an earlier
lower bit is set or \(b_k=1\).
The latter is the retained quotient's
parity and decides a tie. Hence
\[
 Q_k(x)-x =
 -\sum_{j<k}2^j b_j
 +2^k b_{k-1}
       \bigl(b_k\mathbin{\lor}\bigvee_{j<k-1}b_j\bigr).
\]
The zero step exponent has zero error.
Group the first term by bit and let
\(T_j=\sum_{k>j}a_k\). On processing
bit \(j\), the contribution to \(E\)
is
\[
 2^j\left[
    -T_j b_j
    +a_j b_{j-1}(b_j\mathbin{\lor}s_j)
 \right],\qquad
 s_j=\bigvee_{i<j-1}b_i .
\]
At \(j=0\) take \(b_{-1}=s_0=0\).
Thus the next value only needs the
previous bit and the sticky flag
\(s_j\). Update them after scoring
the bit.

**Exact search on an interval.**
Read the bits from low to high.
For each state keep the minimum and
maximum partial scores, with one
partial input for each witness.
Besides the flag and previous bit,
store each comparison of the processed
input prefix with the corresponding
low bits of the two interval bounds.
Each comparison has three possible
values. A new most-significant bit
overrides a comparison if it differs
from the bound's new bit. Otherwise
the old comparison remains valid.
After processing all bits, accept
only states above or equal to the
lower bound and below or equal to
the upper bound. Process through
the larger of the input width and
one past the largest exponent index,
so the final parity test can see a
zero leading bit if needed.
Histories in a common state have
identical possible continuations
and score increments, making it
safe to retain just both extrema.
For a signed interval, split at
zero and use \(Q_k(-x)=-Q_k(x)\)
for the negative part, reversing
signs and extrema. After grouping
the coefficients and building
the suffix sums \(T_j\), the
method uses linear work in the
processed bit width in arithmetic
updates, with at most 36 live
states. This count does not assume
that arbitrarily wide score
arithmetic is constant-cost.

**Effect on one placement.** For
steps two and four and coefficients
both equal to one, the independent
error estimate on \([-32,32]\) is
three. The exact largest absolute
combined error is two. Subtracting
the two branches gives the same
distinction. A tolerance of two
therefore allows that joint
precision configuration.
A separate interval test would
reject it, even before pricing
the service. For example, an
implicit im2col gather can
reuse one source scalar across
two windows whose fixed legal
scales differ. A receiving linear
join can use this exact common
source bound. It can reuse
the existing coarse record at
that guard when changing its
format would require a copied
source or further service.
The gain requires those records
and branch arrivals to be physically
available. No port saving follows
from the numerical bound alone.

The [hosted arithmetic control](https://github.com/Vokerlee/tensor-inference-experiments/blob/f5117d03005ec8f4ceb836ca8a53f1f1e0a5f57d/reports/statistics/2026-12-21-shared-dyadic-rounding/README.md)
checks 4,596 signed interval
and coefficient cases against
direct integer enumeration and
retains witnesses. It also checks
a 60-bit example without
enumerating its domain. For
independent raw source coordinates
one can add their attained
minima and maxima to compute
a tight scalar receiver bound.
Correlations introduced by
runtime scale selection, a
Winograd sum of several source
coordinates, double rounding
and nonlinear downstream regions
require their own model. The
condition above fixes the scales
and directly rounds the same
scalar input in each branch.

## What a dynamically selected scale reveals about error

Consider independently bounded integer
source coordinates, with each scale
group \(G\) choosing the smallest
supported dyadic exponent \(e_G\)
whose symmetric code limit \(L_G\)
covers its maximum absolute value.
Suppose the supported exponents
are consecutive and the tuple of
chosen exponents is now fixed.
An exponent implies
\[
  |x_i|\le L_G2^{e_G}\quad(i\in G).
\]
Above the format floor it additionally
implies
\[
  \exists i\in G: |x_i|\ge d_G,\qquad
  d_G=\lfloor L_G2^{e_G-1}\rfloor+1.
\]
At the floor take \(d_G=0\).
Both constraints together are
equivalent to the observed
selection. They concern exact source
maxima, not maxima read from
already rounded codes.

Intersect the upper caps with
the original coordinate domains
\(X_i\). With the fixed observed
exponents, let \(f_i(x_i)\) be
the contribution of source \(i\)
to one composed linear reader's
signed error. When copies of
that source use several steps,
the [shared-source recurrence](#exact-error-for-dyadic-rounders-sharing-one-source)
can compute its scalar extrema.
For a nonempty conditioned class
the sum of independent maxima is
still attainable if and only if
each group \(G\) has an eligible
coordinate whose maximizing values
include an absolute magnitude at
least \(d_G\). Necessity follows
because an attaining input has
to maximize every summand. For
sufficiency pick a maximizer of
largest absolute magnitude at
each coordinate. Its one value
can satisfy every witness duty
assigned to that coordinate.
The criterion also applies to
overlapping groups. Test minima by
reversing the objective. For the
maximum signed error a failed
criterion proves strict slack
from the independent upper bound,
but does not by itself quantify it.

**Exact conditioned bounds for
nested groups.** If the groups
are disjoint or nested, form the
inclusion tree or forest. Add
singleton leaves for uncovered
coordinates and take proper
children to partition each
internal node. Combine duplicate
group thresholds by their maximum.
All upper bounds have already
been applied at the leaves.
For node \(G\), define
\(F_G(h)\) as the greatest
sum of contributions within
the node, satisfying the local
and all descendant thresholds
and with one magnitude in the
node at least \(h\).
A leaf evaluates the scalar
criterion on its two tails
or its full set if the threshold
is zero. At an internal node
let \(u=\max(h,d_G)\).
If \(u=0\), use the sum
of the children's \(F_C(0)\).
Otherwise use
\[
      F_G(h)=\max_{C}
         \left[F_C(u)+\sum_{C'\ne C} F_{C'}(0)\right].
\]
An impossible case returns
negative infinity and is
excluded from finite witnesses.
At least one child must supply
the joint threshold, and the
others can optimize independently.
Only zero and the finitely many
local threshold values are
needed as table indices.
A passing objective value at a
root sums with the other roots,
if any. This gives both the
bound and attaining values when
the conditioned source class is
nonempty. A nonnested layout
cannot be analyzed by assuming
its overlapping child scopes
are independent.

**A full phase interval can make
the extra information useless.**
Take the same \(L\ge4\) and
the same exponent floor in
all groups. For each covered
coordinate let \(e_i\) be the
smallest observed exponent
among its groups, so that its
tightest scale cap is
\(U_i=L2^{e_i}\).
Assume each coordinate can use
the entire positive interval
up to its cap, with no additional
cross-coordinate constraint.
Assume its vector of local branch
errors is periodic with period
at most \(2^{e_i+1}\). For example
nearest-even errors for steps
at most \(2^{e_i}\) have common
period \(2^{e_i+1}\), because
a shift of that length changes
each retained quotient by
an even integer. At a
nonfloor exponent, relative to
the integer source lattice,
the positive tail
\[
          L2^{e_i-1}<x_i\le L2^{e_i}
\]
contains \(L2^{e_i-1}\) consecutive
integers, at least one full
period under these assumptions.
Shift each such coordinate to
the same residue in this tail.
Floor coordinates and uncovered
coordinates can keep their values.
For every feasible observed
group above the floor, one
member has \(e_i=e_G\).
Otherwise all of its members
would have caps at most
\(L2^{e_G-1}\), contradicting
the selection. That member
now witnesses the observed
group scale. Therefore every
possible error vector from
the product of caps is also
attainable with all the
group maxima conditions.
This includes overlapping
groups. The observed minima
of covering scales do not
further shrink such an error
image. This result is about
functions of those error
vectors. It does not preserve
the unrounded network output
or an input-dependent relative
denominator.

**When the extra information
does help.** Consider three
nonnegative integer sources
bounded by 16, an INT4-style
symmetric limit of seven and
an observed exponent of two
above the floor. The group
maximum must be at least 15.
A receiver adds the errors
of rounding the three
sources independently to
multiples of four. Ignoring
the lower witness gives
an absolute bound of six.
A value of 15 contributes
one and a value of 16
contributes zero. The
conditioned maximum is
five, attained at
\((15,6,6)\). The
minimum is minus four,
attained at \((16,2,2)\).
A tolerance of five admits
the conditioned route
and rejects the cap-only
guard. This is an analytical
example of an additional
source bound shortening
the phase interval. The
format decision may use
the improvement only after
the scale is known and
before the relevant service
deadline.

## When a floating-point scale witness has zero fine error

A finite binary source with \(p\) significand
bits has normal spacing \(2^{E-p+1}\)
in the positive binade starting at
\(2^E\). The spacing is a power of
two and later binades have grids
nested inside this one. The
[RISC-V format table](https://docs.riscv.org/reference/isa/v20260120/unpriv/bfloat16.html)
gives \(p=8\) for BF16 and
\(p=11\) for binary16.
The [covering-scale condition](#what-a-dynamically-selected-scale-reveals-about-error)
can place a required source
value in a region with a
strictly coarser original
floating-point grid.

Let the coarse observer use a
symmetric signed \(b\)-bit code
with \(L=2^{b-1}-1\) and cover
its group at minimum exponent
\(e\) above its floor. At least
one source has magnitude in
\((L2^{e-1},L2^e]\).
For \(b\ge2\), the lower
threshold is in the binade
with exponent \(E=e+b-3\).
If that binade is normal in
the source format, every
finite value in the tail is
a multiple of
\[
                  2^{e+b-p-2}.
\]
If this point is below the
source's normal range, the
smallest subnormal spacing
is an available coarser grid.
A separate dyadic rounder
whose step is no larger than
this grid has zero error on
every tail witness, if its
integer code can hold the
converted value. This uses
exact divisibility of the
source value. It makes no
claim about the error of
rounding it with the original
coarse scale.

**Exact one-group penalty.**
For a separable signed error
score \(\sum_i f_i(x_i)\), let
\(u_i\) be the maximum in
the capped source domain and
\(v_i\) the maximum restricted
to the witness tail.
The exact maximum after
requiring one group witness
is
\[
            \sum_i u_i-\min_i(u_i-v_i).
\]
Ignore coordinates with empty
tail domains in the minimum.
The bound holds because at
least one coordinate pays its
tail penalty. It is attained
by taking the least-penalty
witness and the other independent
maximizers. Minimize by reversing
the score. For the special case
of a reader with coefficients
\(a_i\), one fine rounding step
\(s\), and both signs of the
half-step error attainable at
each coordinate, a tail that
forces zero error gives the
exact absolute radius
\[
       \frac{s}{2}
       \left(\sum_i |a_i|
              -\min_i |a_i|\right)
\]
when any coordinate can be a
witness. A zero-weight source
can absorb the entire witness
constraint. Group membership
and projected weight support
therefore matter even when
the representation is known.

**BF16 and FP16 differ under
the same observed scale.**
Take \(b=8,e=0\), and a
separate branch with step
one quarter. The BF16 tail
above 63.5 uses a grid of
at least one quarter, so
the fine error of its
required witness vanishes.
The corresponding binary16
tail uses a step as small
as one thirty-second, and
its fine errors include
both signs of one eighth.
A four-source unit dot has
radius one half under the
cap alone in either format.
Adding the witness gives
radius three eighths for
BF16 and one half for FP16.
The [finite-format control](https://github.com/Vokerlee/tensor-inference-experiments/blob/5c299bad76e95d500cd2edb0a2a6953ea23317f6/reports/statistics/2026-12-21-float-scale-witness/README.md)
checks every nonnegative finite
encoding of both formats
and preserves the extremal
witnesses across twenty format
and scale cases. A step
one half on the nonnegative
BF16 tail can have positive
error without a negative
counterpart, while the
original unit step attains
both half-step signs there.

The chosen coarse exponent
must be known before applying
this guard. The count of
actual aligned witnesses,
their placement against the
weights and the downstream
receiver tolerance determine
whether a precision or
service comparison benefits.
The guaranteed large
value does not license
discarding any raw bits
needed by other readers.

## Counting exact fine-grid values from the top two binades

Use a binary floating source with \(p\)
significand bits and a symmetric signed
\(b\)-bit covering format with
\(L=2^{b-1}-1\). Let \(E\) be
the binade exponent of the largest
nonzero magnitude in the group. Before
applying a format floor, the minimal
covering exponent \(e\) is either
\(E-b+2\) or \(E-b+3\). The
former step covers magnitudes from
\(2^E\) through
\(L2^{E-b+2}\); the latter
covers the rest of the binade.
Every smaller step fails to cover
even \(2^E\).
A floor can only increase \(e\).

By the
[floating source grid argument](#when-a-floating-point-scale-witness-has-zero-fine-error),
a branch rounding without saturation
at exponent \(e+b-p-2\) changes no
nonzero value whose binade exponent
is at least \(e+b-3\).
That threshold is \(E-1\), \(E\),
or above \(E\) if the floor binds
more strongly. This is a conservative
alignment predicate. Finer binades
can also contain aligned significands.
A normalized subnormal's binade
spacing formula is conservative
because its actual grid is fixed at
the minimum subnormal step.
If the branch step is at most that
grid and every value fits the fine
code, all values are exact without
using any count.

Maintain the magnitude maximum,
the number of values in its
binade, the number in the next
lower binade and the zero count.
Two summaries merge by their
larger maximum binade. A child's
binade counts contribute only
where they match one of the
parent's retained binades.
Anything discarded by a child
would also lie below the top
two adjacent binades of any
parent. Merge the exact magnitude
maximum and add zero counts.
This is the same result as
scanning the combined group
and is independent of grouping
order. It can ride an existing
maximum reduction tree or a
streaming feeder. It still needs
the last group word before
the selected exponent and count
are known. With bank-local
summaries, a child contributes
only the bins allowed by the
global exponent, including zero
which is exact at any admitted
fine step. No additional matrix
multiplication is required to
produce the counts.

**A count need not be a strong
reader observation.** For a fixed
output dot with coefficient
magnitudes \(w_i\) and half-step
bound \(h\) per potentially
inexact value, observing \(k\)
exact positions without their
addresses gives
\[
         h\left(\sum_i w_i-
                    \sum_{r=1}^k w_{(r)}\right),
\]
where \(w_{(r)}\) is the
ascending order. The worst
location of the exact positions
is the set of smallest weights.
This is tight in the count-only
box model in which such a set
is allowed and independent
residual errors elsewhere can
reach both half-step extrema.
The actual quantized sources
can give a smaller error.
Apply the formula per cohort
if its count is known. A
full mask replaces the sum
of smallest weights by the
sum at the known exact
positions. For a common
absolute tolerance across
matrix outputs, the maximum
over outputs can be computed
offline as a function of one
count; the runtime checks
one count with the scale.
A cohort-conditioned table
has more entries or needs
a more conservative rule.

The [archived FC2 slice](https://github.com/Vokerlee/tensor-inference-experiments/blob/46273033090078218b446c26148bdeddbb712681/reports/statistics/2026-12-21-grn-alignment-counts/README.md)
checks 108 groups of 128
BF16 source values and 96
prepared weight rows. The
streamed predicate and its
bank-local counts agree with
direct evaluation. There are
a median of seven guaranteed
exact lanes and 22 actually
exact lanes at the fine step.
At the strongest output bound
in each group, the median
reductions against the cap-only
guard are 0.146 percent for
the total count, 0.364 percent
for four logical cohort counts
and 7.293 percent for the
positional binade mask.
The full divisibility mask
reaches 18.577 percent.
A single required witness
improves no tested panel.
The fine branch assumes
enough integer range. The
replay isolates a linear
component of FC2 and gives
no guarantee of a downstream
GRN or whole-network error.
Nor does the improvement
alone justify a matrix-sized
mask-weighted runtime bound
or a physical lane shuffle.

## Partitioning counts by the weights seen by a reader

Consider the [same count-only model](#counting-exact-fine-grid-values-from-the-top-two-binades)
with half-step error \(h\) and a fixed
partition of source indices into cohorts.
Let \(w_{ji}=|A_{ji}|\) for reader \(j\).
For a given exact-alignment mask, knowing
the counts yields a conservative bound
larger than the positional bound by \(h\)
times the weight of the actual exact
positions minus the weight of the
smallest allowed positions in their
cohorts. This difference concerns
information in the two certificates.
The gap need not be realized as error
on one numerical input.

**Exact worst gap.** For one cohort \(C\)
with \(n\) members, sort its weights
\(w_{(1)}\le\cdots\le w_{(n)}\).
If \(k\) exact positions are declared,
the largest possible gap between the
count and mask bounds, divided by \(h\),
is the sum of the \(k\) largest
minus the sum of the \(k\) smallest.
It is attained with the largest
\(k\) positions exact. This gap
increases by
\(w_{(n-k+1)}-w_{(k)}\) when
the count changes from \(k-1\)
to \(k\). It peaks at a middle
count and equals
\[
                  \sum_{i\in C}|w_{ji}-m_{jC}|,
\]
where \(m_{jC}\) is any median
of the cohort weights for that
reader. When every positional
mask is admissible, the worst
gap for that reader is the sum
of these median deviations over
cohorts, times \(h\).
This is an upper bound if
architectural or input constraints
rule out some of those masks.
For a vector of per-reader bounds,
the worst coordinatewise gap is
the largest of the individual
worst gaps, even if different
masks attain them.

**One reader and equally sized
cohorts.** A minimax partition may
sort the lanes by that reader's
weight and group successive
equal-size blocks. To see this,
fix medians of an optimal partition
and order the groups by these
centers. If two assigned weights
are out of order across two
centers, exchanging them cannot
increase their summed absolute
distances. For \(a\le b\) and
\(u\le v\), this follows
from \(|a-u|+|b-v|\le
|a-v|+|b-u|\).
Exchanging until there are no
inversions produces the sorted
blocks with the required sizes.
Recomputing the medians can
only improve the objective.
If all readers have a common
nondecreasing weight order,
the same grouping minimizes
every reader's worst gap.
This covers common ordering
without requiring proportional
weight rows.

For a conflicting case take
four lanes, two equal cohorts
and reader weight vectors
\((0,0,1,1)\) and \((0,1,0,1)\).
Each reader has a zero-gap
partition on its own. No common
partition attains both, and
any partition gives one reader
a worst gap of \(2h\).
No bank scheduling assumption
is needed for that numerical
obstruction. With general
reader rows, any nonnegative
weighted sum of the reader
gaps is a clustering cost
on the sensitivity vectors
\((w_{ji})_j\), using weighted
absolute coordinate distances
to their cohort medians.
Optimizing such a sum does
not in general minimize the
largest reader gap.

**When counts preserve every
reader's bound.** For the full
vector of bounds and all
positional masks, a cohort is
lossless exactly when all
its source lanes have the
same vector of absolute
receiver coefficients. If
two signatures differ, placing
the only exact lane at
either position gives the
same count and different
positional bounds. If the
signatures agree, multiplication
by the count recovers the
weighted exact mass at every
reader. With a maximum cohort
size \(m\) and no layout
constraints, the smallest
number of lossless cohort
labels is
\(\sum_s\lceil n_s/m\rceil\),
where \(n_s\) counts lanes
having signature \(s\).
A coarser grouping can still
be enough for a fixed scalar
threshold or an admitted
subset of masks.

**How to realize the partition.**
A weight-informed group can
change the placement of the
source and the matching
matrix weights. Their joint
permutation preserves the
declared linear map, but
a gather or bank issue
may now have a different
calendar. Alternatively
keep the physical placement
and attach a static logical
cohort label to each lane.
The existing maximum scan
can combine two-binade
summaries per label, with
no full dot product for
the guard. The selector,
counter storage, grouped
reductions, guard lookup
and the transfer of count
metadata then have to fit
the same physical budget.
The two implementations trade
bank movement against metadata
routing. In either case
a reduced median gap is
an architecture benefit
only if it admits a
format or placement at
a relevant tolerance and
before the last decision tick.

## Redistributing a dyadic scale across fixed MX payloads

Use the finite MXFP8 blocks defined in the
[OCP MX v1.0 specification](../../literature/papers/2023-ocp-microscaling-specification.md).
A block has 32 FP8 element codes and one E8M0 scale
\(2^a\), with integer \(-127\le a\le127\). Field code 255
is reserved and there is no zero scale. Restrict decoded
values to the range required by the device and the numerical
reference. MX specifies block-dot semantics. Exact precedence
and precision inside an implementation are separate constraints.

For the
[late-scale relocation](COMPOSITION.md#moving-a-common-accumulator-scale-to-the-output),
suppose row \(i\) of one K group needs a factor \(2^{-m_i}\)
relative to its original products. Preserve all FP8 codes.
For activation exponent \(a_i\) and weight exponent \(b_j\),
the nonzero product scale needed at a contributing row–column
pair is \(2^{a_i+b_j-m_i}\). This requirement preserves
individual scaled block contributions, independently of
whether unrelated products could cancel in the final output.

If the graph connecting participating activation and weight
blocks is connected, every exponent-only solution must be
\[
                  a'_i=a_i-m_i+c,\qquad b'_j=b_j-c
\]
for one integer \(c\). Indeed, subtract the required exponent
sum from \(a'_i+b'_j\). On every used edge, the residual
left shift equals the negative right shift. Connectivity
propagates the same offset to every vertex. Conversely any such
offset gives the required exponent sum. For disconnected
components the offsets may be chosen independently, subject to
other sharing constraints of the interface. An all-zero block
need not impose a product-scale equation. A version still owed
to another reader must be preserved or served by a separate view.

For one connected component, exponent representability is
therefore exactly the nonemptiness of the integer interval
\[
 \bigcap_i[-127-a_i+m_i,\,127-a_i+m_i]
 \ \cap\ \bigcap_j[b_j-127,\,b_j+127].
\]
Intersect also with any narrower bounds induced by the decoder,
element ranges, and the certified accumulation domain. With
fixed programmed weights only \(c=0\) is available. If weights
are prepared ahead of runtime, a fixed offset for all admitted
row shifts must satisfy the intersection over their whole
admissible range. If the device can form several views of the
same weight codes, those views differ in exponents rather than in
the codes. They may still require distinct weight programming.

For example, with \(a=-127\), \(m=1\), and \(b=0\),
compensating at the activation alone would need exponent \(-128\).
The choice \(c=1\) instead leaves the activation exponent at
\(-127\) and adjusts the weight exponent to \(-1\). Their sum
is the desired \(-128\). The activation code for 16 and
the weight code for 1 make the decoded values and desired
product normal in an FP32 execution. If another activation row
shares that weight block and has \(a=127\), \(m=0\), and
code for \(1/8\), its upper exponent limit requires \(c\le0\).
Thus a union of individually feasible rows has no single offset,
even with finite, individually representable products. Separate
weight views, repartitioning or a fallback are required under
the declared product obligations.

### Minimum static alternatives for scalar offsets

Suppose each independently dispatchable tile or domain requires
one offset from a known interval, and a prepared context with
offset \(c\) can serve any demand containing \(c\). A set
of prepared offsets that covers all required domains is a set
of points hitting all intervals. The minimum cardinality is
attained by picking the earliest remaining right endpoint,
removing all intervals it meets and repeating. A solution must
hit the interval that ends first. Moving its chosen point to
that right endpoint retains every interval still containing
the original point because none ends earlier. Iteration proves
the greedy count. If one context binds a distinct offset for
each K group, each tile admits a **tuple** of offsets. The
one-dimensional result then applies only when each group may
select its view independently or the whole context uses a single
common offset. Count the cost of making those alternatives
visible to the multiplier before selection.

## Correcting the combined block-dot exponent

The [MX shared-offset condition](#redistributing-a-dyadic-scale-across-fixed-mx-payloads)
applies when adjusted scales must themselves be encodable and
presented as ordinary MX operands. It need not bind an internal
block-dot path. Keep all original activation and weight codes
and metadata. Let \(D_{ij}\) be their unscaled block dot and
let \(m_i\) be the additional requested row shift. Present
\[
                  2^{a_i+b_j-m_i}D_{ij}
\]
to the accumulator by adding \(-m_i\) to the combined
exponent **before** its first range-limiting conversion or
rounding. This gives the same real block contribution as an
exact rescaling of the original operands. It permits distinct
row shifts using one original weight image. It also satisfies
the two-row counterexample from the preceding section, in which
individual operand exponents cannot realize both shifts with
the same prepared image.

For bitwise matching, fix the accumulator reference explicitly.
If it rounds a fixed block contribution, the corrected path
must compute the same unscaled dot and scale it before that
rounding. If it adds the block and the previous accumulator
before one final rounding, the exponent correction must occur
before their alignment and addition. Fixed-width clipping,
flush-to-zero or an implementation-specific change in the
unscaled reduction can invalidate either route. For example
with \(a=b=64\), \(D=1\) and \(m=1\), the desired block
contribution is \(2^{127}\), a finite normal FP32 result.
Rounding the uncorrected block value \(2^{128}\) to FP32
first produces overflow under nearest-even, and later scaling
cannot recover the finite result.

For the full finite input ranges of E8M0 and a row shift
\(m\in[-127,127]\), the exact raw exponent sum before
rejection has range \([-381,381]\), requiring ten signed
two's-complement bits. Without the correction the range
\([-254,254]\) needs nine. Both operands can instead be
left unchanged in storage while the activation side computes
and sends a virtual exponent \(a-m\) in nine signed bits.
Adding \(b\) then needs the same ten-bit sum. These minima
concern **lossless transport of those complete integer ranges**.
A restricted admitted range or a design that classifies results
using the normalized block exponent can use narrower state.

In particular, checking the raw combined exponent alone is
insufficient. For E4M3, each unscaled finite code is a
multiple of \(2^{-9}\) and has magnitude at most 448.
For an exact 32-term unscaled dot,
\(2^{-18}\le |D|\le32\cdot448^2\) when \(D\ne0\).
Its leading binary exponent therefore lies in \([-18,22]\).
For E5M2 the corresponding bounds are \([-32,36]\)
from its minimum nonzero magnitude \(2^{-16}\) and
maximum finite magnitude 57,344. The normalized exponent of
the corrected dot is the raw combined exponent plus this
leading exponent. For example a corrected combined exponent
135 with \(D=2^{-18}\) gives a normal FP32 magnitude
\(2^{117}\), although 135 exceeds the maximum FP32 exponent.
Zero dots need no range test on their exponent. The true
representability check also accounts for the significand near
range boundaries and whether subnormals are supported. These
are parameter-width bounds, not estimates of datapath area.

### One row shift can leave block alignment unchanged

Let \(e_k=a_k+b_k\) be combined exponents of K blocks in
one output context and \(D_k\) their unscaled dots. If the
same shift \(m\) applies to all of them, then for any chosen
anchor \(E\)
\[
 \sum_k 2^{e_k-m}D_k
   = 2^{E-m}\sum_k 2^{e_k-E}D_k .
\]
Thus a reduction that aligns the block values relative to a
common exponent may keep those shifts and adjust only the
common anchor. This applies when the relative reduction domain
and its rounding do not depend on the absolute exponent and
there is no early range-limiting conversion. A pre-existing
unscaled preload cannot be included in this transformation
as though it had the same factor. Align it to the adjusted
anchor before final rounding, or prove that an equivalent
preload scaling preserves the reference. If shifts differ
between dot blocks, a single output factor cannot preserve
every block contribution of independent data. In particular,
on inputs with just one nonzero block at a time that factor
would have to equal the requested factor for each block.

## Observing enough MX exponents to choose an early context

In the [shared-offset model](#redistributing-a-dyadic-scale-across-fixed-mx-payloads),
write \(v_i=a_i-m_i\) for each participating activation block.
An early observation \(z\) describes a set of possible histories
with conditional extrema \(\ell_i(z)\) and \(u_i(z)\) of
\(v_i\). If a block is inactive on some histories, take these
extrema only on histories where the block imposes a constraint.
For a fixed sharing component and a fixed available RHS offset
set \(C_B\), the common offsets safe on every such history
are exactly
\[
 C_B\ \cap\ [\,-127-\min_i\ell_i(z),\quad
                         127-\max_i u_i(z)\,].
\]
For each block and each history, its adjusted exponent must be
between −127 and 127. Intersecting those constraints over
histories and blocks gives the interval. This uses actual
conditional extrema, and does not assume the extrema of
different blocks are jointly attained. Outer interval bounds
can give a cheaper sufficient test. Taking separate extrema
of \(a_i\) and \(m_i\) is only sufficient unless their
relative variations have been accounted for. For example, when
\(a_i=m_i\) throughout the admitted histories, the difference
is always zero despite the two quantities varying.

When the late shift \(m\) is common to the entire component,
an early producer can summarize only the original activation
exponents. If their overall conditional range is
\([a_-,a_+]\) and both bounds are admitted independently of
the common shift, offset \(c\) is safe for the late shifts
\[
                  m\in[c-127+a_+,\ c+127+a_-].
\]
Thus a single ordinary context can cover at most
\(255-(a_+-a_-)\) consecutive integer shifts. If the range
spans both extreme finite E8M0 exponents, the context must
match the actual shift exactly. If some exponents or rows are
correlated with the shift, compute their conditional difference
bounds instead of imposing a larger Cartesian product.
All these statements concern exponent representability, with
decoder range, nonzero support and arithmetic validity checked
under the same histories.

### One output bit can require reading every metadata group

Use two prepared offsets \(\{0,1\}\) for one shared context,
with an admissible weight exponent zero. In each of \(n\)
logical observation groups there are two activation blocks.
The first has requested shift one and ordinarily has activation
exponent one. The second has shift zero and ordinarily has
activation exponent zero. Both adjusted differences are then
zero. Admit either the all-ordinary history or one exceptional
group of either of these types:

- Its first activation exponent is −127, making its adjusted
  difference −128 and forcing offset 1.
- Its second activation exponent is 127, making its adjusted
  difference 127 and forcing offset 0.

Points at the extremes can use nonzero finite E4M3 codes such
as 16 and \(1/8\) respectively to keep their scaled blocks
representable in the corresponding valid contexts. The other
blocks may use code 1. This construction needs neither special
E8M0 encodings nor multiple simultaneous exceptions.

A deterministic policy that must commit to a single ordinary
context on the all-ordinary history cannot stop without
distinguishing both possible exceptions in every unread group.
If a whole group is still unread, the two exceptional histories
on that group agree with everything observed while requiring
opposite offsets. If a probe returns exactly one whole group's
two fields, the all-ordinary history therefore requires all
\(n\) probes, even though its final decision is one bit.
Reading all groups suffices. If probes instead return individual
fields, a certificate for offset 0 needs every first field
checked, while one for offset 1 needs every second field checked
on that same ordinary history. Returning a safe fallback on
ambiguous histories is valid, but cannot provide the proposed
guaranteed single-context commitment there.

More generally, on a fixed ordinary history let \(F(c)\)
be the individually perturbable fields that can invalidate
context \(c\) while leaving all other fields unchanged and
retaining at least one valid alternative. If each probe returns
a known set of fields, every certificate for \(c\) on that
history must cover \(F(c)\). When all other allowed histories
differ in at most one field and there are no other objections
to \(c\), coverage is also sufficient. This turns the cost
of locating a one-bit choice into a field-coverage problem.
A pre-existing aggregate that is guaranteed to report the
relevant extrema can change this observation interface.

## When rounding creates an empty matrix packet

For symmetric uniform integer quantization, let \(Q\ge1\)
be the largest positive code and \(s\) the power-of-two step.
Round to nearest even without saturation. A value is represented
by numeric zero exactly when \(|x|\le s/2\), including both
ties. For a nonzero quantization group of maximum magnitude
\(M\), a finest covering scale with no active exponent floor
satisfies
\[
                     M/Q\le s<2M/Q .
\]
Thus \(M>sQ/2\ge s/2\). At least one code in that group
survives. If each quantization group is contained in one
physical issue packet, a nonzero packet cannot become entirely
zero under this policy. This is a property of the scale rule
and its layout, independent of how many other lanes round to
zero. An active minimum exponent can instead make the selected
step coarser than the unconstrained covering step. An
asymmetric integer format has the analogous check against its
decoded zero point, with clipping and tie conventions checked
for that format.

The same argument extends to a finite floating element format
with positive minimum element \(u\) and maximum finite value
\(Q\). The largest magnitude that rounds to zero is then at
most \(su/2\) under nearest rounding.
The finest power-of-two covering scale obeys
\(M>sQ/2\), so a format with \(Q\ge u\) preserves the
existence of a nonzero element when neither scale-floor
rounding nor flush-to-zero changes the declared rule.

If a scale group \(g\) spans several issue packets, with
scale \(s_g\), the necessary and sufficient test for the
uniform-integer case is
\[
        \max_{i\in P\cap g}|x_i|\le s_g/2
        \quad\text{for every nonempty intersection with }P .
\]
A shared covering scale allows a small packet to vanish next
to a larger packet. Within one such group, if packet magnitude
is at most \(M_g/(2Q)\) it certainly vanishes, and if it is
at least \(M_g/Q\) it cannot vanish. Between those thresholds
the dyadic scale selection matters. Treat a packet holding
only padding as structurally empty and track it separately
from packets whose represented zeros depend on activation
values.

## Bounded moment state with a growing exponent anchor

For one normalized row of signed integer codes, let block
\(i\) have scale \(2^{k_i}\). Its exact contribution to a
first or second moment sum is \(v_i=2^{p k_i}M_i\),
with \(p=1\) and \(M_i\) the code sum, or \(p=2\) and
\(M_i\) the sum of code squares. See the
[grouped moment identities](COMPOSITION.md#deferring-block-scales-through-normalization-moments).
Choose a nonnegative fractional width \(f\) for this moment
and a streaming anchor \(a_i=\max_{j\le i}k_j\).
The current storage unit is \(u_i=2^{p a_i-f}\).
This anchor never decreases. Store inclusive interval endpoints
as integers \([L,H]\) meaning \([u_iL,u_iH]\),
initially a zero-width interval.

When the anchor grows, let the new unit be \(du\) for an
integer power of two \(d\). Rebase the endpoints as
\[
              L' = \lfloor L/d\rfloor,\qquad
              H' = \lceil H/d\rceil .
\]
Then add \(\lfloor v_i/u_i\rfloor\) to the lower endpoint
and \(\lceil v_i/u_i\rceil\) to the upper endpoint.
Induction proves enclosure of the exact signed sum.
For a first moment, floor division of negative values is
essential. Truncation toward zero could move the lower
endpoint above the true sum. If using lower endpoint plus
integer width \(B=H-L\), rebasing needs only
\[
    L'=\lfloor L/d\rfloor,\qquad
    B'=\left\lceil\frac{(L\bmod d)+B}{d}\right\rceil
\]
with a nonnegative Euclidean residue. An incoming block
adds either zero or one to the width, according to whether
its contribution is exact in the current unit. The low
discarded bits determine both updates.

There is a bound on the total physical width that does
not grow with the number of exponent changes. At a rebase
from \(u\) to \(u'\), each endpoint was on the old grid.
Each outward move is therefore at most \(u'-u\).
The combined growth attributable to all reanchors is at
most \(2(u_f-u_1)\), where \(u_f\) is the final unit.
If \(I_i=1\) exactly when \(v_i/u_i\) is nonintegral,
the final physical width is bounded by
\[
             u_f B_f\le\sum_i I_i u_i+2(u_f-u_1).
\]
The additions can make the interval wider even when their
signs later cancel. The result is a worst-case enclosure,
with the width recurrence retaining tighter actual bounds.
With \(G\) blocks, \(B_f<G+2\). In particular, 128
blocks need an 8-bit width counter per moment. If the
final anchor is known ahead of arrival, a fixed-grid
implementation has no rebase term. It still rounds each
block separately and has to pay for making that anchor
available before the first block arrives.

For the 4,096-lane signed INT8 case, choose separate
fraction counts \(f_S,f_Q\). At the final maximum
exponent, the absolute exact first moment in its unit is
at most \(4096\cdot127\cdot2^{f_S}\). The second
moment is at most \(4096\cdot127^2\cdot2^{f_Q}\).
The same bounds apply on every prefix at its current
anchor. Including outward width, the first lower endpoint
fits \(20+f_S\) signed bits and the second fits
\(26+f_Q\) unsigned bits. Both positive endpoints also
fit these widths in this geometry: the margin to the next
power of two exceeds 129 units for either moment.
This covers moment registers, with exponent representation,
block scratch, the variance product and the reciprocal root
accounted for separately.

For example \(f_S=4\), \(f_Q=6\) gives 24- and
32-bit lower endpoints. Adding both width counters gives
72 bits before the anchor and control fields. The
[exact minimum-anchor control](COMPOSITION.md#deferring-block-scales-through-normalization-moments)
uses \(46+3r\) bits for the two exact moments at admitted
exponent spread \(r\) in this example. At spread eight
the exact pair takes 70 bits, so the proposed interval
moment registers alone do not save storage there. At larger
spread the fixed-width route may help. For RMSNorm only,
the second moment with \(f_Q=6\) and its width take
40 bits, compared with 42 for exact accumulation at spread
eight. The fraction counts here are illustrative, not
selected for any observed accuracy target.

## Exact centered moment state on a common lattice

Let a row contain \(n\) represented lanes \(x_j=u a_j\)
on a common dyadic lattice \(u>0\). A causal origin is
\(b=u c\) for an integer \(c\) available before the first
lanes that will use it. If \(|a_j-c|\le R\) for the
admitted row class, keep
\[
           T=\sum_j(a_j-c),\qquad U=\sum_j(a_j-c)^2 .
\]
On every prefix, a signed register of
\(1+\lceil\log_2(nR+1)\rceil\) bits holds \(T\), and
\(\lceil\log_2(nR^2+1)\rceil\) unsigned bits hold \(U\).
A zero-width unsigned field denotes a known zero. Exact
LayerNorm uses the centered values \(u(a_j-c-T/n)\)
and the variance \(u^2(nU-T^2)/n^2\). The arithmetic
identity is an instance of
[shifted-data variance](../../literature/papers/1983-chan-sample-variance.md);
the design condition also requires a known lattice, an
available origin, and a certified residual bound. If a
first lane supplies \(c\), the class diameter is a valid
radius. A known interval midpoint gives radius at most
half the diameter rounded up. Using a midpoint of the
actual row before it is known requires prior metadata,
buffering or a separate pass.

Let a block use codes \(q_j\) with step \(s\) and count
\(m\). If its existing reduction yields
\(S_g=\sum q_j,\ Q_g=\sum q_j^2\), the contributions
to the *physical* centered moments are
\[
         sS_g-mb,\qquad s^2 Q_g-2bsS_g+mb^2 .
\]
Divide by \(u\) and \(u^2\) respectively to get the
integer contributions. The formulas permit a correction
at block rate with the original wide intermediates.
If \(b/s\) is integral, another route computes
\(q_j-b/s\) exactly on the native code lattice. Its
scratch width is determined by the residual range, not
just the original code width. When \(b/s\) is fractional,
the direct route needs exact alignment or a certified
extra rounding term. A late transition to centered
statistics also has a price. At prefix length \(m\),
moving the origin by \(\Delta\) in lattice units gives
\(T'=T-m\Delta,\ U'=U-2\Delta T+m\Delta^2\).
A rectangular enclosure of \(T,U\) yields width
\(w_U+2|\Delta|w_T\) for \(U'\) before output
rounding. The width is exact for a full rectangle and
can overestimate an attainable moment set. Deferred
selection can therefore enlarge the uncertainty of the
second moment even in exact arithmetic.

For a concrete state comparison use \(u=1\), 4,096
lanes and the admitted range \([62,66]\). A first
block at step 64 must supply 64, so it establishes
\(c=64\). Further blocks may use step one. The
centered route uses 15 signed and 15 unsigned bits,
plus an 8-bit signed origin if encoded literally.
Dedicated raw unsigned accumulators over the same
class use 19 and 25 bits. These are register costs
for two specified representations. For this class the
origin can also be fixed from the early step and range
contract. Neither count is a general lower bound for
all encodings, and merge scratch, metadata and
retained lane codes are separate.

## Finite correction bits depend on the receiver image

For the [mixed reader cut](COMPOSITION.md#shared-translation-state-at-a-mixed-reader-cut),
fix the residual \(r\) seen by all correction decoders
and let \(A_r\) be its finite set of attainable
origins. A common fixed-width exact record for the
origin needs at least
\[
           \left\lceil
               \log_2 \max_{r:A_r\ne\varnothing}|B A_r|
           \right\rceil
\]
bits, where \(B A_r=\{Ba:a\in A_r\}\) is the
set of joint required corrections. For fixed \(r\),
different joint corrections cannot have the same
record. Conversely an index in a fixed enumeration of
\(B A_r\) suffices when both sides know \(r\) and
can implement the indexing. This is a fixed-width
information bound independent of organization. It makes
no claim about the time to form the index, decode a
particular output, handle a larger unknown \(A_r\), or
keep \(r\) available. If the observations at a
decoder differ from \(r\), use the actual side
information in the distinction argument.

For a concrete family of eight lanes, let the two sets
of normalization slices use the partitions
\(\{12,34,56,78\}\) and \(\{23,14,67,58\}\), where
each two digits denote a pair of lane indices. Their
joint translation components are \(1\) through \(4\)
and \(5\) through \(8\). For a zero residual take
both component origins independently from
\(\{0,\ldots,255\}\). The row \(W x=x_1+x_5\)
needs 511 possible corrections and nine bits, compared
with sixteen literal origin bits. For \(W x=x_1+256x_5\)
the range is exactly \(0,\ldots,65535\) and sixteen bits
are necessary. Both rows give real correction rank one.
All input codes and the two coefficients are exactly
representable in BF16, and both sums are exactly
representable in FP32, so retaining the FP32 matrix
output makes the distinction a finite arithmetic example.
The count can change if the contract ends at a narrower
cast. In the first example the image index is the sum
itself and requires only one addition.

## Exact dyadic residual coding before irreversible publication

The [range and congruence descriptor](#a-compositional-sufficient-condition)
also gives a necessary-and-sufficient test on a completed
finite block. Write the represented values \(x_i=u a_i\)
in a common dyadic unit \(u\), where \(a_i\) are
integers. Seek \(a_i=c+2^j q_i\) for an integer
origin \(c\), integer \(j\ge0\), and fixed code
interval \([L,H]\). Let \(m=\min a_i\) and
\(M=\max a_i\). For any candidate \(j\), a code exists
exactly when
\[
  a_i\equiv a_0\pmod{2^j}\ \text{for all }i,\qquad
  M-m\le (H-L)2^j .
\]
Necessity follows by subtracting two encoded lane
values. For sufficiency, any origin in
\[
    [M-H2^j,\ m-L2^j]\ \cap\ (a_0+2^j\mathbb Z)
\]
works. Under the congruence condition both endpoints
are in the required residue class, so a nonempty
interval suffices. For example \(m-L2^j\) sets the
minimum lane to code \(L\). If a physical header
restricts \(c\), intersect with its representable
origins as well.

For a nonconstant block the largest possible dyadic
step is fixed by the lowest set bit in the integer OR
of all \(a_i\mathbin{\mathrm{xor}}a_0\), using a
common signed word width. Lower bits coincide in the
two's-complement representations precisely when the
difference is divisible by the corresponding power of
two. Consequently testing the diameter at the largest
permitted step decides existence when the origin may
be arbitrary on the lattice. A constant block has no
congruence restriction on \(j\) and can use code zero
if it is available. The OR formula is an observation
rule in the common integer unit, not an instruction
to interpret raw floating-point bit patterns that way.
It needs scale alignment or an equivalent descriptor
derived from the producing operations. The minimum
unit of a local tensor class should be charged
separately from supporting the entire floating-point
exponent range. The claim is about represented numeric
values. Signed zero, NaN and infinity need explicit
semantics in a bit-level contract.

For signed eight-bit codes with both endpoints
available the maximum span is 255 code steps.
The two BF16 blocks \(\{1,4\}\) and
\(\{1,129/128,4\}\) share the same extrema.
The first fits with unit step. The second requires a
step no coarser than \(1/128\), yielding a span of
384 steps and excluding an exact signed eight-bit
representation. Small absolute size alone cannot
guarantee a suitable lattice. Conversely a positive
BF16 block guaranteed to stay in a known normal
exponent bin has \(a_i\) in \([128,255]\) at the
bin's fraction unit. A fixed origin \(c=192\) then
gives a signed seven-bit range \([-64,63]\) for all
continuations within that bin.

For an irrevocable streaming header, before committing
\(c,j\) apply the test to the **union of values** over
all possible completions consistent with the currently
visible prefix. A common frame works for every
completion exactly when it works for this union. This
differs from testing each completion with its own
frame. For instance, for first value zero and
continuations containing either \(-255\) or \(255\),
each of the two BF16 blocks fits signed eight-bit
codes at unit step. Each has a unique admissible
origin, \(-127\) or \(128\), respectively. The
first lane must therefore use code \(127\) or
\(-128\). No unchanged first code can work in both
completions, even if the header itself were delayed:
for each block the odd difference 255 excludes a
coarser dyadic step and the diameter excludes a finer
one. Exact admission in such a case needs an early
producer guarantee, retained information for replay,
a separately tagged segment, or a wider code.

## Merge exact BF16 frame evidence in the producer pass

For a nonempty finite numeric block \(S\), write \(m_S\)
and \(M_S\) for its extrema and let
\(g_S=\min_{x\in S}\nu_2(x-m_S)\), with
\(\nu_2(0)=+\infty\). For a nonzero dyadic number
\(\nu_2\) is the exponent after extracting its odd
integer significand. The value \(2^{g_S}\) is the
coarsest step in the
[frame test](#exact-dyadic-residual-coding-before-irreversible-publication)
for a nonconstant block. Two nonempty summaries combine as
\[
  \left(\min(m_S,m_T),\ \max(M_S,M_T),\
      \min\{g_S,g_T,\nu_2(m_S-m_T)\}\right).
\]
To see this, each within-block difference and the
difference between the two representatives must be a
multiple of any legal step. Conversely all differences
in the union can be expressed as signed sums of those
terms. The extrema and exponent therefore match a
direct summary of the union. This also proves
associativity, with an empty-block identity handled
separately. A singleton initializes both extrema to its
value and the exponent to \(+\infty\).

No accumulator spanning the full BF16 exponent range
is needed for that merge. Express each finite nonzero
BF16 value as \(s\,2^e\) with an odd signed integer
\(s\), \(|s|\le255\). If two such values have different
exponents, the valuation of their difference is the
smaller exponent because the smaller-exponent term is
odd in that unit and the other is even. When their
exponents coincide, subtract the two signed odd
significands, test for zero and count trailing zeros
of the magnitude of the difference. Comparing with a
zero value uses the exponent of the nonzero term.
The difference of two significands is at most 510
in magnitude, requiring ten signed bits.
For finite BF16, the valuation of any nonzero
difference is in \([-133,128]\), using the smallest
subnormal unit and the bound \(|x-y|<2^{129}\).
A nine-bit field can also encode \(+\infty\).
Thus the running numeric summary for a known
nonempty group is 41 bits: two BF16 extrema and
the valuation. Add initialization or exception state
if needed. The count excludes datapath temporaries
and the chosen output header.

The final diameter test for a 255-step code can
also avoid a full-width fixed-point subtract. For
two nonzero distinct extrema with canonical exponents
\(e,f\), any candidate \(j\le g_S\) must satisfy
\(j\le\min(e,f)\) if \(e\ne f\). If
\(|e-f|\ge9\), the larger exponent's term has
magnitude at least 512 units of \(2^{\min(e,f)}\)
and the other at most 255. Their difference in
magnitude is at least 257, which rejects this frame
for either sign pattern. If \(|e-f|\le8\), align
only those two significands and subtract. The exact
difference magnitude is at most 65,535 in the finer
of their units. Compare the resulting at-most-16-bit
magnitude times its step with \(255\cdot2^j\)
by their leading exponents and significands. Equal
or zero extrema use the direct constant or
one-term test. This gives a finite bound on the
arithmetic in the admission decision; it does not
prove that the post-admission subtract, origin
encoding and publication meet a given hardware cycle.

## BF16 continuations can expose fifteen silent FP32 bits

The [monotone state reduction](#composing-exact-records-through-monotone-stages)
applies to ordered FP32 accumulation with fixed finite
suffix products. For each admitted suffix \(s\) let
\(f_s(p)\) be the final BF16 numeric value obtained
from the FP32 prefix state \(p\). Each FP32 update
with a fixed finite product is nondecreasing in the
accumulator, as is the terminal rounding. Assume
finite numeric results and no contract to distinguish
signed zero. If the admitted prefix states are
\(p_1<\cdots<p_m\), split an adjacent pair at
index \(i\) if some \(s\) has
\(f_s(p_i)\ne f_s(p_{i+1})\). The number of
necessary and sufficient fixed record labels is one
plus the number of these splits, with a known common
suffix domain and no other available prefix information.
This specializes the order argument to actual FP32
feedback rather than collapsing a floating-point
suffix to a real sum. A sound elimination certificate
for all suffixes is that both interval endpoints give
the same final BF16 value for each suffix. The
endpoint result may depend on the suffix, which the
decoder must receive or otherwise reconstruct.

A reachable stress case uses
\[
             p_n=1+n\,2^{-23},\qquad 0\le n<2^{15}.
\]
All these FP32 numbers round to the same BF16 value
\(1\). They can be built in a fixed prefix order from
BF16 products with unit weight: add \(1\), then
\(h\,2^{-15}\), then \(\ell\,2^{-23}\), where
\(n=256h+\ell\), \(0\le h<128\) and
\(0\le\ell<256\). Each term is an exact BF16 number
and each addition is exact in FP32. Now allow
the suffix to choose any \(d=256a+b\) in the same
integer range. Apply the three BF16 terms
\(-1,-a\,2^{-15},-b\,2^{-23}\) in that order.
The FP32 updates are exact, and the final pre-cast
value is \((n-d)2^{-23}\). Taking \(d=n\)
distinguishes \(p_n\) from every other prefix in
the family: only \(p_n\) gives numeric zero. A
nonzero value with magnitude at least \(2^{-23}\)
cannot round to BF16 zero. Thus fifteen bits are
necessary and sufficient for this family even though
the immediate BF16 cast discards every distinction.
If the same prefix instead has a known zero suffix,
its final BF16 value is independent of \(n\), and
no such bits need survive. A smaller output alphabet
does not determine the continuation width.

## Positive suffixes can still cross every rounding midpoint

For the [FP32 prefix family](#bf16-continuations-can-expose-fifteen-silent-fp32-bits),
let \(u=2^{-23}\) and \(p_n=1+nu\) for
\(0\le n<32768\). Use a suffix consisting entirely
of nonnegative BF16 products with unit weight.
For two prefixes \(p_n<p_m\), choose the suffix
sum \((32768-n)u\), using its high and low base-256
digits as two BF16 terms in fixed order. Both
terms and all FP32 updates are exact. Both paths
stay in the positive FP32 binade \([1,2)\).
The smaller prefix reaches the BF16 midpoint
\(1+32768u\) and rounds to \(1\) by the even tie
rule. The larger one crosses it and rounds to
\(1+2^{-7}\). Thus nonnegative accumulation and a
fixed exponent binade still allow every adjacent
pair of this family to be separated. No cancellation
or FP32 rounding transition is needed.

## A phase certificate for an ordered BF16 continuation

Let the reference accumulator be FP32 with
round-to-nearest-even, and let its positive prefix
and all of its ordered suffix states stay in one
normal binade \([2^E,2^{E+1})\).
The FP32 step is \(u=2^{E-23}\) and the BF16
step there is \(g=2^{E-7}=2^{16}u\).
If all exact suffix products and internal offsets
are multiples of \(g\), each original FP32 update
is exact in that binade. Consequently the final
state is \(p+mg\) for an integer \(m\). BF16
rounding is exact rounding of this value to the
indexed grid of step \(g\), including the possible
rounded result at its upper endpoint. Writing
\(Q_g\) for this rounding:
- If \(p\) is not a midpoint, \(Q_g(p+mg)=Q_g(p)+mg\)
  for any \(m\).
- If \(p\) is a midpoint, the same equation holds
  for even \(m\). For odd \(m\) the opposite
  direction at the midpoint is selected.

Thus an early BF16 code suffices for the numeric final
output if the products are known multiples of \(2g\),
or if the prefix is known not to be a midpoint.
The stronger \(2g\) rule on each term is sufficient,
but an even sum of grid offsets also suffices.
If only the multiples-of-\(g\) condition is
guaranteed, retain a three-valued tag for whether
the prefix is below its rounded code by \(g/2\),
above it by \(g/2\), or not a midpoint. When \(m\)
is odd, the tag gives a correction of \(-g,+g,0\)
respectively to \(Q_g(p)+mg\). The tag resolves
the two distinct ties that can share one rounded
even code. This is a result about the final output.
Intermediate readers still require their own
certificate, and the proposed integer-grid update
is distinct from seeding an unchanged FP32 pipeline
with the rounded prefix. A rounded seed can itself
take an exact intermediate out of the binade.

For reference, the previous prefix family with at
most 32 late terms drawn from \(\{0,2^{-6}\}\)
satisfies this rule with \(g=2^{-7}\) and even
offsets. The prefix code \(1\) and a legal suffix
grid sum suffice. The support still includes nonzero
updates. This is a controlled comparison with the
positive midpoint-crossing family, not a rate claim
for a native model.

## Coupled nearest-even feedback bounds early rounding drift

Consider two FP32 accumulators with the same ordered
exact additive terms, with round-to-nearest-even after
each addition. One starts from the reference prefix
\(p\), the other from \(Q_g(p)\), its numeric BF16
rounding. Assume that for each update both exact inputs
to FP32 rounding and the resulting states lie in the
same positive normal binade with fixed FP32 step
\(u\), so rounding on this domain is to the uniform
grid. Assume also that both seeds lie there. Write
\(g=2^{16}u\) for the corresponding BF16 step.

In grid units, adding the same term and rounding
has a simple action on the difference of the two states.
For a term whose fractional part is not \(1/2\), the
update translates both integer indices by the same
integer, preserving their difference. At a half-integer
term both resulting indices are even. An even incoming
difference is preserved by translation invariance of
nearest-even by an even number of grid steps. An odd
incoming difference can change by one unit in either
direction at this first tie and then becomes even.
After that it remains unchanged for all further common
updates in the binade. The absolute seed difference
is at most \(g/(2u)=32768\) grid units. Since that
limit is even, an initially odd difference is smaller
by at least one, so even the possible increase at
the first tie leaves
\[
           |p_{\rm final}-\widehat p_{\rm final}|
                 \ \le\ g/2
\]
before the terminal BF16 rounding. Two real inputs
separated by less than \(g\) cannot cross two distinct
BF16 midpoints in this grid. Hence the final
numeric BF16 values differ by at most \(g\), independent
of suffix length or product phases. The same proof
applies to the negative counterpart after reversing
signs. It requires the common update and its finite
rounding, not exact real addition throughout.

The BF16 bound is attained. In \([1,2)\) take
\(p=1+u\), whose seed rounds to \(1\), and add
the single exact BF16 term \(g/2=2^{-8}\).
Both FP32 updates are exact. The rounded seed's
path lands on the BF16 midpoint and rounds to
\(1\). The reference's path is above the midpoint
and rounds to \(1+g\).

A sufficient bound also holds across changes of binade
if both trajectories share the same binade during each
update, although the binade may vary from one update
to the next. Let \(u_*\) be the largest encountered
FP32 step and \(d_0\) the absolute seed difference.
Then
\[
             D=2u_*\left\lceil d_0/(2u_*)\right\rceil
\]
bounds the difference at every update. Indeed \(D\)
is an even translation on every finer dyadic grid.
On that uniform grid monotonicity and translation
invariance bound the difference of the rounded pair
by \(D\). This use of uniform rounding defines the
intermediate comparison even if an auxiliary translated
point would fall outside the domain where that grid
represents actual FP32 values. A larger common step
can make \(D\) exceed the original \(g/2\). If the
two exact update inputs straddle a binade boundary,
the shared-grid argument does not apply to that step.

For a counterexample to simply keeping the original
BF16 bound after a larger binade, let \(g=2^{-7}\),
\(p=1+g/2\) and \(\widehat p=1\). Add the same
exact BF16 terms \(3g/4,\ 2^{17},\ -2^{17}\) in
that order. The first addition is exact. At the
second update the coarser FP32 step is \(2g\).
The two operands have offsets \(3g/4\) and \(5g/4\)
above the common grid point \(2^{17}+1\), so the
updates round to that point and its successor.
The last addition is exact and returns \(1\) and
\(1+2g\), both exact BF16 values. They differ by
two steps of the original BF16 binade even though
both trajectories finish there.
