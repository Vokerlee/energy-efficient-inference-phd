# From a graph to an architecture decision

[Argument](README.md) · [Current gap](PLAN.md) · [Proof index](../../notes/README.md)

## One graph

Let a tensor graph have operations as vertices and tensor dependencies as
edges. Unroll repeated steps for a declared horizon. Fix the legal inputs,
quality criterion at the receiving operation, output deadlines and available
resources. A plan includes arithmetic, layout, schedule and any decisions
made during execution. Such decisions can use only information already observed.

**Information.** If the same possible continuation forces different answers
after two histories, the stored state must distinguish them. A summary
must also support the next update. See [successive cuts](../../notes/core/decision-memory-across-cuts.tex)
and [why a cheap answer can be expensive](../../notes/core/observation-work-and-bits.tex).

**Implementation.** Turn a state bound into a physical requirement only after
specifying rereads, recomputation, data movement and lifetimes. Two intermediate
values can share an address if their actual accesses allow it. See the
[in-place construction](../../notes/supporting/reuse-between-matrix-and-vector-stages.tex)
and [fallback costs](../../notes/core/precision-commitment-and-fallback-memory.tex).

**Worked counterexample.** The raw GRN schedule holds 48,384 B and needs
768 B for a destination at first issue. The resulting 49,152 B bound depends
on that dependency. At 48,960 B three early-projection traces fit in the
slower-ingress profile. This rules out simply copying the raw bound to
every plan. Equal latency and quality still require verification.
[Record and assumptions](https://github.com/Vokerlee/tensor-inference-experiments/blob/306d38d67f467ed3cc9e7c6cf94651f42cfdfab6/reports/statistics/2026-12-20-grn-relative-capacity/README.md)

## One family

For a graph $g$, let $P_g(i)$ be all eligible plans at memory capacity
index $i$. Let $b_p$ be the required transfer budget of plan $p$. Graphs
are compiled separately and run one at a time on the same device.

$$
f_g(i) = \min_{p\in P_g(i)} b_p,\qquad
F(i) = \max_{g\in\mathcal G} f_g(i).
$$

A lower bound for $f_g$ must cover every eligible plan. One feasible
plan gives an upper bound. An empty set of plans makes the capacity
infeasible. A shared decision before graph identity is known requires a
different feasibility test.

**Selection algorithm.** Assume known nonincreasing curves on $m$ capacities,
integer values in $[0,R]$ and a nonnegative integer transfer allowance $d$.

1. Start with no selected graphs and their maximum cost set to zero.
2. Find the largest capacity where the full maximum exceeds the selected maximum by more than $d$.
3. Retain a graph attaining the full maximum there. Update the selected maximum pointwise.
4. Stop when no violation remains.

The tight worst-case number retained is $\min(m,\lfloor R/(d+1)\rfloor)$.
This [bound and sharpness construction](../../notes/supporting/graphs-preserving-resource-requirements.tex)
do not compute the underlying curves. At zero allowance even two choices
per graph can require retaining every graph. The unresolved step is to
infer constraints from structure before exhaustive mapping.

## Required information with delayed readers

Fix a boundary that every eligible implementation crosses before the
reader is revealed. Let $x$ range over a finite set of reachable histories
and $q$ over continuations, with $X_q$ the histories compatible with $q$.
An implementation carries a single message $s(x)$ across the boundary.
For continuation $q$, let $r_q(x)$ include the additional observations
available by the deadline, including reads from slower memory. Let
$A_q(x)$ be the set of outputs accepted at the required accuracy. These
sets are defined at the receiver, so they can include errors introduced
by nonlinear vector stages as well as by a matrix reduction. Any data
already moved downstream before the boundary must count in the message
or in the declared observations.

**Necessary condition.** For every message value $j$, continuation $q$ and
observation $z$ with a nonempty class, require
$$
\bigcap_{\{x\in X_q:\ s(x)=j,\ r_q(x)=z\}} A_q(x)\ne\varnothing.
$$
The receiver sees the same information for all histories in the
intersection and must produce a common permissible answer. Conversely,
if the intersections hold, selecting one answer per nonempty class
defines a decoder in the abstract model. Physical sufficiency requires
that the prefix can form the message and the receiver can implement
this decoder within the allocated service, storage and time.

If each $A_q(x)$ is a singleton, join two histories by an edge when
some common continuation gives them identical observations and distinct
required outputs. Then a state encoding is valid in the abstract model
exactly when it properly colors this graph. Each color is one message
value, so the state bound is $\lceil\log_2\chi\rceil$ bits, with $\chi$
the chromatic number. For general acceptance sets, jointly incompatible
sets of histories can be larger than pairs. Use the intersection
condition in that case. The distinction follows the
[joint-compatibility argument](../../notes/core/joint-compatibility-of-receiver-responses.tex).

To rule out an architecture, the condition must cover all its legal
observations. One way to obtain a lower bound is to give the decoder
the full transcript allowed by the contract, even if a real decoder
could only read part of it. An implementation-dependent transcript
requires proof that it is recoverable from the retained message and
this larger transcript. Unrestricted refetch or recomputation can
invalidate a claimed bound.

### Joint removal of retention and reread

For a constructive case let $x=(u,v)$ be two independently variable
$m$-bit words. A reader, revealed after the state is committed, requests
one word. A single port delivers the other word before the deadline under
the declared address contract. With that port, $m$ bits suffice. Store
$u\mathbin{\oplus}v$ and recover the requested word with a vector XOR.
They are necessary because fixing the other word leaves $2^m$ requested
values with identical observations. Without that port all $2^{2m}$
histories are pairwise distinguishable. At least $2m$ bits are necessary,
and retaining both words attains the bound. The two constructions
fit a common deadline provided it covers the charged reread and XOR.
The port contract excludes a direct reread of the requested word,
early emission of either output, and a second observation channel.

Starting with $2m$ state bits and the port, either the extra $m$ bits or
the port can be removed individually. Their joint removal is infeasible.
This also holds for a family of these graphs with word lengths at most
$m$ and at least one of length $m$, since its largest member establishes
the necessity and the constructions cover every member. More generally
intersect the acceptable capability sets of the separately mapped graphs.
For a fixed finite set of capabilities whose addition preserves all
existing plans, a proposed removal set is infeasible exactly when it
contains an inclusion-minimal infeasible subset. Single-capability tests
can detect only the singleton subsets.

The word example establishes the effect under its access contract. The
open step is to derive bounds on the observations for a real mixed
matrix and vector graph. A quantized summary, a convolution lowering or
a recomputation can each alter that contract. A resource count for a
specific implementation supplies a candidate plan and cannot exclude
the other paths.

### A time-bounded observation interface

A shared list of observations is sufficient for the previous argument,
but is unnecessary for a weaker bound. Fix a continuation and choose
$N$ reachable histories with pairwise disjoint accepted output sets.
Suppose the information crossing the boundary from the prefix has at
most $2^b$ values. Count only observations that can vary among these
histories. Conditional on the retained state, suppose a decoder can
receive at most $c$ bits of information about the prefix through the
remaining interfaces before its deadline. More precisely, require at
most $2^c$ possible complete transcripts for each state. Then
$$
b+c\ge \lceil\log_2 N\rceil .
$$

Indeed each complete decoder view covers at most one chosen history.
There are at most $2^b 2^c$ views, irrespective of how a plan chooses reads
in response to earlier observations. In a synchronous implementation
with a fixed number of port cycles, pad the observed transcript and
count all variable incoming fields, including any independently varying
availability indicators. Addresses computed by the decoder from its
view do not carry new information. A source-selected address or a varying
arrival time can carry information and must be charged. An early result
or a compressed checkpoint must also be counted if used by the receiver.
Fixed weights and a recomputation using only the decoder view cannot
increase the number of views.

A physical argument can use a boundary at the end of one-shot source
delivery and a later output deadline. At that boundary count all local
state that can influence the receiver. Bound the total information
obtainable from outside that state through all later allowed ports.
This covers implementations that transform, reorder or compress the
source before the boundary. It also covers recomputation after it,
provided any input data for that recomputation crosses one of the
counted interfaces. The bound can fail if a data-dependent output is
already delivered and exempted from accounting. With graph-specific
packs and one common interface budget the family must satisfy the
largest of the packing bounds, even if each graph uses its own lowering.

### Retention after accounting for a correlated branch

Suppose a later branch guarantees a value $z=R(x)$ to the receiver by
the target deadline. The comparison keeps this path in both devices.
If the compiler moves work across the boundary, the guarantee must
still hold and its computation, storage and transfer must be paid.
For any fixed $z$ and continuation, pack mutually incompatible outputs
among histories with $R(x)=z$. If the largest such packing has size
$N_*$, the retained state and the *additional* transcript must satisfy
$b+c\ge\lceil\log_2N_*\rceil$. The proof counts views conditional on
$z$, using the same state and service budgets as above. Treating the
late branch as both a fixed condition and extra replay bits would
count the same information twice.

For one exact output and no more observations, the abstract optimum
is the maximum number of distinct outputs on any one fiber of $R$,
rounded up to bits after taking the base-two logarithm. Necessity
follows by counting. To attain it, assign consecutive labels to the
distinct outputs separately inside each fiber. The decoder uses
$z$ to interpret the label. This assumes the encoder can compute the
fiber label from the full history and the decoder can realize the
table. Those operations and the lifetime of $z$ still need a service
check.

For a real linear segment, let $Rx$ be the guaranteed late operand
and let the required output on a fixed activation region be $Lx+d$.
For example, after a skip projection $Ax$, a projection $BRx$ on the
late operand and a fixed ReLU mask $D$, take $L=D(A+BR)$.
The dimension of the output variation at fixed late operand is
$$
s=\operatorname{rank}(L|_{\ker R})
 =\operatorname{rank}\begin{bmatrix}R\\L\end{bmatrix}
  -\operatorname{rank}(R).
$$
The rank identity follows by projecting the image of the stacked map
onto the image of $R$. The kernel of that projection consists of the
pairs $(0,Lv)$ with $v\in\ker R$. With no replay, an exact linear
representation needs at least $s$ retained scalars if a reachable fiber
contains an open set relative to that affine space. Fewer rows leave a
direction in $\ker R$ on which the representation is constant but the
output changes. An input set restricted to an affine subspace can be
handled by parameterizing that subspace before forming the maps.
Conversely choose $s$ rows of $L$
whose classes form a basis modulo the row span of $R$. Keep their
values. Every output row is a linear combination of those rows and
the late operand. The same argument applies to one jointly required
stack of outputs or multiple possible queries when the guaranteed
late operand is common and the decoder has no query-specific replay.

A scalar rank is insufficient for a bit claim. Suppose a legal fiber
contains a grid $x_0+\Delta Vt$, where $t\in\{0,\ldots,K-1\}^{s}$,
$RV=0$ and $LV$ has full column rank. A fixed activation region must
contain the chosen grid. If $\sigma_{\min}(LV)\Delta>2\varepsilon$,
distinct outputs have disjoint Euclidean error balls of radius
$\varepsilon$, giving $b+c\ge\lceil s\log_2 K\rceil$. For irregular
reachable sets, apply the packing test directly. Actual low-bit or BF16
rounding also requires the actual receiver map. A real affine region
alone does not certify its finite-precision version.

This restriction can change which bank is worth removing. If
$D A$ factors through $R$, on that activation region the late path
determines the exact output without retaining skip information.
A feasible decoder still needs the required operations and time.
If $DA$ varies along $s$ independently reachable directions in
$\ker R$, every design must preserve or recover them, irrespective
of its internal matrix lowering. A small late operand can therefore
be sufficient if it preserves the needed directions. Counting its
bytes alone cannot determine this.

The [archived SANA residual replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/5ad8bce97545a56a3195e5482f024b2be068feeb/reports/statistics/2026-12-18-sana-finite-skip/README.md)
supplies a concrete limit on reusing an affine proof. The actual
receiver rounds the gated product and the sum, and a shared skip
norm need not determine the increment. The replay compares
descriptors and a known-skip oracle on captures. It does not show
which histories share the same late operand on the legal input
domain. It can therefore challenge the receiver assumptions but
cannot establish the packing or the removable bank for SANA.

### Finite output grids and the granularity of replay

The output representation can itself change a storage lower bound.
Consider one fiber of the guaranteed late operand. Suppose each output
coordinate independently ranges over $n$ consecutive points on a grid
of pitch $\delta$, and each returned coordinate must lie on that same
grid. Use an absolute infinity-norm tolerance $\varepsilon$. Each
returned value serves at most
$$
h=2\lfloor\varepsilon/\delta\rfloor+1
$$
consecutive levels. Partition the $n$ levels into consecutive groups of
at most $h$ and return a central grid point of each group. This attains
the tolerance. Conversely, select level indices $0,h,2h,\ldots$.
Two such levels have no common *representable* acceptable result.
Indeed a value agreeing with both would have an integer grid index
within $\lfloor\varepsilon/\delta\rfloor$ of both indices.
Thus $K=\lceil n/h\rceil$ is the exact number of labels for one
coordinate without replay. With independent coordinates, take the
product of the one-coordinate packings and of their encoders.
The argument applies when allowed returns inside the target range
lie on the same grid. For absolute error, any return outside that range
can be clamped to the nearest target endpoint without increasing its
error. If denser interior outputs or another representation are legal,
account for them. With unrestricted real outputs use
$h=1+\lfloor 2\varepsilon/\delta\rfloor$ instead.

Now consider $m$ such groups of $w$ coordinates. One read returns
the raw packet for one group, whose content on the chosen packing
depends only on that group's $w$ selected levels. Other fields,
including service times, carry no information. At most $r\le m$
packets can arrive before the decode deadline. Even an adaptive
sequence with at most $r$ reads has at most $K^{wr}$ transcript
leaves for each state value on the selected packing. At a fixed
state and read prefix the next request is determined. A fresh packet
has at most $K^w$ possible values under the restricted packing.
Repeated requests cannot increase that bound. The selected
$K^{wm}$ output obligations give
$$
b\ge\left\lceil w(m-r)\log_2 K\right\rceil.
$$
This differs from using the entire BF16 payload as independent
replay bits. At any fixed late value the raw packets may reveal far
fewer distinct responses on the witnesses forcing the state lower
bound. A fixed strategy attains this information bound if the
encoder can already identify the unreplayed groups' labels. Pack
their label tuple into an integer using base $K$, and reread the
remaining groups. This attains the bit bound with unrestricted
encoder and decoder work. A separate per-coordinate code with
$\lceil\log_2K\rceil$ bits can cost less to execute. The appropriate
physical upper bound includes all codec work, scratch and packet
service.

**Architectural consequence.** For the 128 consecutive BF16 grid
points from 128 through 255, the pitch is one. With absolute
tolerance $3.5$ and BF16 at the observed output, there are $K=19$
classes. Leaving one 128-coordinate packet without reread requires
at least 544 bits even with unrestricted encoding. A fixed
four-bit-per-coordinate buffer has 512 bits and cannot do it.
A decoder returning unrestricted real numbers would need only
$K=16$. At tolerance $4$ the BF16 grid has $K=15$, and a four-bit
label with a grid-valued lookup suffices if its execution fits the
physical schedule. The example uses a product domain and a declared
output tolerance. It identifies exactly which port or precision
choice to check; it is not an allowance for any particular model.
If the reference is produced by a matrix reduction followed by a
nonlinear stage, the product structure and allowed results must
be certified at that receiver. The
[common-skip rounding calculation](../../notes/others/precision/shared-skip-finite-increments-20261218.tex)
explains why output grids should be checked after both operations.

### Deriving retention bounds from a final-output contract

A local error cap can certify a particular implementation. To exclude
a smaller device, use the actual output contract. Fix a common
observed continuation and the guaranteed late operand. For two
reachable histories with states $x$ and $y$, let $F(x)$ and $F(y)$
be the exact reference *at the final receiver*, including its
specified finite arithmetic. If their output obligations are balls
of respective radii $\epsilon_x,\epsilon_y$, and
$$
\|F(x)-F(y)\|>\epsilon_x+\epsilon_y,
$$
the retained state and permitted observations must distinguish
them. For a relative norm contract the radii are
$\epsilon_x=\epsilon\|F(x)\|$ and $\epsilon_y=\epsilon\|F(y)\|$.
A lower bound on the denominator of a relative error is useful
for a sufficient certificate. To infer incompatibility use an
*upper* bound on the sum of the two radii. A pair that passes this
separation test contributes to the packing lower bound. Pairwise
nonseparation alone does not certify a single decoder output for a
class with many histories or restricted output values.

The following estimate makes the test computable on a restricted
suffix. Write $F=f+e$, where $f$ is a real graph with the same
common continuation, and $e$ contains reference roundoff and any
other explicitly bounded discrepancy. Use Euclidean norms and the
induced matrix norm. On the segment between $x$ and $y$, suppose
$\|Df(u)-J\|\le\eta$ and
$\|e(x)-e(y)\|\le\omega(x,y)$. Then
$$
\left|\|F(x)-F(y)\|-\|J(x-y)\|\right|
 \le \eta\|x-y\|+\omega(x,y).
$$
Integrate the derivative difference over the segment and use the
reverse triangle inequality. If there is a uniform bound
$\|e\|\le E$, use $2E$ for $\omega$. Shared rounding and cancellation
can give a tighter bound than $2E$. One fixed piece of a ReLU
suffix has $\eta=0$ in exact real arithmetic. A segment that
crosses a gate boundary needs a different estimate or the literal
finite receiver. A point Jacobian alone supplies no bound on
$\eta$.

For a lower bound, choose a reachable grid in a conditional input
fiber, with differences in a subspace $V$. If the minimum gain of
$J$ on $V$ is $\sigma>\eta$, separation follows whenever
$(\sigma-\eta)\|x-y\|-\omega(x,y)>\epsilon_x+\epsilon_y$.
With a uniform positive separation this yields an output packing
without introducing a local tolerance. A nearly invisible direction
does not satisfy this sufficient test. That failure alone never
shows that the direction is safe to remove.

For an upper bound, take an encoder whose decoded states
$\widehat x$ lie in a certified domain. Suppose the suffix
actually selected by the implementation differs from $F$ at
$\widehat x$ by at most $E_{\rm route}$. It suffices that
$$
\|J(x-\widehat x)\|+\eta\|x-\widehat x\|
 +\omega(x,\widehat x)+E_{\rm route}\le\epsilon_x
$$
for every required input and continuation. Keep encoding cost,
decode time, fallback, occupied buffers and service in the feasible
witness separately. Both tests use the same eventual output metric,
and may leave a gap between the necessary and sufficient capacity.
The [article's graph error model](../../publications/gemm-simulator-accuracy/parts/s3_model.tex)
supplies the derivative interpretation, including contributions along
multiple paths. Measured propagation on selected inputs does not
supply a uniform remainder or a lower gain over a legal fiber.

**Limit identified in the archive.** The
[SANA residual replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/5ad8bce97545a56a3195e5482f024b2be068feeb/reports/statistics/2026-12-18-sana-finite-skip/README.md) verifies a finite receiving
operation and guards a local relative error budget on recorded inputs.
It provides neither a global application tolerance nor an upper
bound on variation of the remaining diffusion suffix. Its numbers
can compare local policies. They cannot rule out a thinner retention
bank under an application-level quality contract. A route comparison
on the local contract is still well-defined if it names that contract
and charges its physical resources. Inferring the application
contract from observed errors would make the comparison circular.

### One record for different late receivers

Consider a cut at which the writer sees a residual $u$ in the
Euclidean ball of radius $\rho$ in a linear space $H$. A common
late operand has already been conditioned on. The receiver index
$q$ becomes available only after the cut. For each index the
required output is $a_q+L_q u$ and the tolerance is the same
absolute Euclidean radius $\epsilon$. Assume all indices are
possible for all residuals in this conditional domain. The writer
retains $b$ exact real linear fields and the decoder has no
additional read. The decoder may be nonlinear.

For any encoder $B:H\to\mathbb R^b$, the least worst-case error is
$$
E(B)=\rho\max_q\|L_q|_{\ker B}\|_2.
$$
For the lower bound, take $u=\pm\rho v$ with $v$ a unit vector
in $\ker B$. The records and index coincide. One decoded output
must incur error at least $\rho\|L_qv\|_2$. For the upper bound,
the record determines the orthogonal projection of $u$ onto
$(\ker B)^\perp$. Decode the receiver on that projection. The
discarded component lies in $\ker B$ and has norm at most $\rho$.
Minimizing over common encoder row spaces gives the exact
linear-record criterion. For one receiver, the optimal subspace
uses its leading right singular vectors. With a late index it
must serve the whole family of receiver maps.

A class with a closed-form capacity separation takes
$H=\mathbb R^m$ and $L_q u=u_q$ for $q=1,\ldots,m$. It can
describe a matrix-produced vector whose later vector operation
selects a coordinate. If $P$ projects onto $\ker B$, then
$$
\max_q \|P e_q\|_2^2
  \ \ge\ \frac{\operatorname{tr} P}{m}
  \ \ge\ \frac{m-b}{m},
$$
where $e_q$ is the $q$-th coordinate vector and $b\le m$.
Consequently deleting even one field requires
$\epsilon\ge\rho/\sqrt m$. This first deletion threshold is
attainable by keeping the projection onto the hyperplane with
zero sum of coordinates. Its omitted unit direction is
$\mathbf 1/\sqrt m$, so the error is at most $\rho/\sqrt m$ for
every selector. Below that tolerance all $m$ fields are necessary.
If the writer is instead given the exact selector before the cut,
one field suffices at zero error. A late predictor with multiple
still-possible selectors must handle their common uncertainty
even if each selector alone has an exact one-field solution.

This establishes a storage-or-visibility decision for a class of
mixed graphs under the specified interface. An early selector can
replace a wider record only if its production and delivery precede
the writer's last access. A different implementation can keep an
addressable source and issue the single indexed read after the
selector arrives. That design pays for the source lifetime and
requires one feasible read before the deadline. The common
hyperplane record instead pays for forming and accessing its
coordinates and realizing the decoder. A reduction in real
dimension certifies a finite storage reduction only with an encoding
and numerical budget. In particular, if its encoding and decoding
contribute at most $\delta$ in the final metric, the single-field
saving is numerically sufficient at $\epsilon\ge\rho/\sqrt m+\delta$.
The theorem supplies neither $\delta$ nor a cycle estimate.

### A convolution followed by a vector receiver

Consider the same interior stride-one 3-by-3 convolution producing one
2-by-2 output tile, followed by bias and ReLU. Freeze all source words
except four in the patch. Let these four range independently over an
$m$-bit alphabet. Assume their four-column submatrix of the reference
tile map is invertible, and that all four ReLU coordinates are active
on the selected finite input set. Invertibility holds for the top-left
four words with a corner-tap filter, where this submatrix is the
identity, and for sufficiently small perturbations of that filter.
A common bias can make the ReLU coordinates active throughout this
finite set. Each of the $2^{4m}$ histories then has a distinct exact
output. If an approximate contract permits an output ball around each
reference, count a subset of histories with pairwise disjoint balls.
The exact contract gives $b+c\ge4m$. In particular a design with
$b=3m$ and $c<m$ fails for this tile whatever the internal order of
spatial extraction, transforms, matrix computation and vector work.
The inequality alone does not establish feasibility above the bound.

There is also a finite-tolerance version. Let the input alphabet be
$2^m$ equally spaced levels with spacing $\Delta>0$ and let $\sigma>0$
be the least singular value of the four-column map. For a Euclidean
output tolerance $\varepsilon$, choose every $d$-th level, where
$d=\lfloor 2\varepsilon/(\sigma\Delta)\rfloor+1$. The distance between
different selected inputs is at least $d\Delta$ and their reference
outputs have distance at least $\sigma d\Delta>2\varepsilon$.
With $k=1+\lfloor(2^m-1)/d\rfloor$ selected levels per word, the
interface must satisfy $b+c\ge\lceil4\log_2 k\rceil$. For example, an
eight-bit source with $\sigma\Delta\le2\varepsilon<2\sigma\Delta$
gives $k=128$ and needs at least 28 bits. A design retaining only a
four-bit code for each word needs at least 12 additional bits by the
deadline. The example uses an absolute receiver tolerance and grants
the decoder any four-bit-per-word representation with that total
size. Other live state derived from the source must be included in $b$.


The [same-source rounding control](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-16-lowbit-convolution-vector-contract/README.md)
gave identical tiles across im2col and Winograd in all 72 common-source
controls. Rounding separate representations can change the accepted
outputs. In that record, a ReLU threshold reversed the ranking of
pre-activation squared errors in 27 of 36 INT4 cases and 15 of 36 E2M1
cases. This tests where to evaluate the acceptance condition. It does
not measure the packing size for real network inputs. For a finite
set, merging histories into one quantized code is admissible only if
the retained state and legal later observations still give a common
permissible answer. [The feeder comparison](../../notes/supporting/convolution-lowering-feed-retirement-and-receiver-20261216.tex)
supplies separate bank-service and transform costs required for
sufficiency. The packing bound does not impose either lowering's
individual bank access schedule.

### A packet-level boundary with a feasible schedule

Consider a family of fixed, stride-one 3-by-3 convolutions producing a
2-by-2 tile on 128 channels, followed by bias and ReLU. The four pixels
in the upper-left 2-by-2 region vary independently. Each channel is one
of the integers 0 through 255. The other pixels are known constants, zero
in the construction. Use a nonsingular integer channel map at the
upper-left tap, for example disjoint 2-by-2 blocks with rows $(2,1)$ and
$(1,2)$. The other taps can be nonzero maps. For the witness, use diagonal
maps with entries 0 or 1. Add a positive integer bias. The four output
vectors depend on the four unknown vectors by a block triangular map
with the nonsingular tap on its diagonal. Order the pixels by row then
column to see this, since all other taps address later pixels. On this
domain ReLU stays active. Outputs are integer, and any two inputs differ
in at least one output component by at least 1. An absolute infinity-norm
tolerance below $1/2$ separates all $2^{4096}$ output obligations.

The read contract is common to the family. Data initially arrives in
BF16. At the end of ingress the accelerator may keep at most $b$ bits
of data-dependent state. This includes any early accumulators and data
left in staging or passed ahead. The original source remains in an
immutable backing store. During a fixed service window, a port can
return at most $r$ packets, each one a previously specified pixel
address and its full 128-word BF16 vector. Read addresses may be chosen
from the local state and earlier responses. Service events are
data-independent. Output has no audience before the boundary and
no uncounted path supplies input information later. The comparisons
retain the same output deadline and the same service window.

Each response is physically 256 B and has at most $2^{1024}$ possible
payloads, because the 128 values are drawn from a 256-element alphabet.
Known pixels contribute no variable information. The adaptive
transcript yields at most $2^{1024r}$ possibilities for each initial
state. Pad unused fixed service slots; skipping one is determined by
the view and supplies no independent information. Every plan therefore
satisfies
$$
b+1024r\ge 4096.
$$
This necessity allows arbitrary internal arithmetic, encodings and
convolution lowerings with the declared interface.

For $b=1024k$ and $k\in\{0,1,2,3,4\}$ the bound is attainable if
$r\ge4-k$ and the remaining resources below are available.

1. During ingress, store any fixed $k$ of the unknown pixels as exact
   unsigned eight-bit codes. Packing fits the declared ingress service.
   Clear other input-dependent state before the boundary.
2. In the service window, recover the remaining $4-k$ pixels. Store
   them in a common workspace in the same eight-bit representation,
   released for allocation after the boundary. Its maximum payload,
   including the already retained pixels, is 512 B. Separately reserve
   the same 256 B arrival staging and its decode service in all designs.
3. After the window, use the same direct 3-by-3 schedule. For each
   output pixel, unpack each source vector, issue nine K128 by N128 BF16
   operations, accumulate the FP32 partial vectors and apply bias and
   ReLU before output. This serial witness uses 36 matrix issues and
   reserves the weight service, operand staging, FP32 result and
   accumulator space, vector operations and output transfers. Its
   integer-valued arithmetic fits exactly in BF16 inputs and FP32
   products and sums for the specified tap and bias ranges, for example
   bias 1. Set the common deadline to the end of the service window
   plus the time budget for that complete serial schedule. The issue
   count alone does not determine that time budget.

At $b=4096$, the reread port can be removed. At $b=2048$, retention at
the ingress boundary can be halved if two packets remain available.
Removing both leaves $b=2048$ and $r=0$, which violates the necessary
condition. This is a joint choice between an ingress retention bank
and a guaranteed reread service. The common later workspace is still
required. These packet counts and deadlines are a design contract
and symbolic schedule for a BF16-width interface. No measured latency
or power is inferred. If workspace is physically shared, the effect
on total SRAM depends on which other state is live at that boundary.
Mixed layouts, noninteger activations, an earlier output release or
a reread service that can carry additional information require revising
the contract.

## One device

Use the [last-reader and deadline test](SERVICE.md) when a representation
change or direct capture alters a reservation on a fixed resource order.

| Proposed capability | Consequence to derive before testing | How the argument can fail |
|---|---|---|
| On-the-fly precision selection | An observation arrives early enough to save a real issue or storage block. | Recovery or [the cost of observing](../applications.md#a-quantitative-rejection-test) consumes the saving. |
| Alternative convolution paths | One mapping crosses a service or capacity limit. | [Transforms, overlap or output cost](../../notes/supporting/winograd-im2col-hardware-comparison.tex) change the ordering. |
| Reused local storage | Last read precedes overwrite under every required reader. | [Another reader](../applications.md#shared-activations) extends the lifetime. |

A design recommendation requires a causal implementation, an equally
constrained static alternative, and an independent test at the stated output.

### Certifying choices for the family

Let $a$ specify the available operations and representations, storage
capacities, port service and deadlines. For a graph $g$, let $U_g(a)$ be
its legal input histories and continuations. Compare architectures on
the same $U_g$ and output acceptance sets. A plan for $g$ on $a$ chooses
its lowering and layout from the known graph and acts causally on input
data. It certifies support only if it meets the output and resource
obligations for every input in the contract. A trace certifies execution
on its declared input, so it can also serve as a witness for an
explicitly restricted evaluation domain.

For each graph, construct an inner set $I_g$ of architectures from
feasible plans and an outer set $O_g$ from necessary conditions.
Inclusion requires the same graph, inputs, accuracy and deadline in
both constructions. A sufficient condition for family support is
$a\in\bigcap_g I_g$. Any $a\notin\bigcap_g O_g$ is excluded for the family
by a graph whose necessary condition failed. Outside the inner set
but inside the outer set, the current evidence leaves the choice open.

A strategy-specific necessary condition defines an outer set for that
strategy. If a list of strategies covers every legal plan, take the
union of their outer sets before intersecting across graphs. A bound on
one route cannot exclude the others. A common interface bound such as
the [packing condition](#a-time-bounded-observation-interface) can
intersect the whole union. Charge simultaneous peak storage, occupied
ports and the deadline in the same trace when constructing an inner
set. Separate best cases for these three quantities do not compose into
one witness.

### When one graph can represent another in a device comparison

A graph with fewer operations need not have weaker hardware
requirements. One way to certify the implication is to restrict
a larger graph's legal histories and carry its whole execution
over to the smaller contract. Let $G$ be the graph to keep in a
test family and $g$ a candidate for removal. A sufficient
condition, uniform over the architectures under comparison, is:

1. Each legal history of $g$ induces a legal history of $G$.
   At every physical input or control event used by the execution
   of $G$, the required value and observation can be supplied
   causally. Account for input adapters, pending values and port
   events at the same boundaries as in the measurement.
2. The required outputs of $g$ can be read from outputs of $G$
   with a fixed map $D$. For each legal input, every result
   acceptable for $G$ maps to a result acceptable for $g$.
   The mapped outputs arrive by the deadlines of $g$.
3. For any feasible implementation of $G$, the embedding and
   output map, together with that implementation, fit the same
   architecture and budgets. This is automatic for an interface
   restriction with externally supplied constants at existing
   delivery events and an externally selectable subset of outputs.
   If a device must perform the adapters, account for them using
   certified slack on each resource while they are live.

The implementation of $g$ runs the feasible plan for $G$ with
the induced history and applies $D$ at its outputs. These
conditions establish feasibility of $g$ whenever $G$ is
feasible. Thus dropping $g$ from a conjunction of support tests
preserves the feasible architecture set. Because the argument
uses a complete legal execution, changes to the lowering menu,
including selection between direct convolution and Winograd, do
not invalidate it when the same three conditions continue to hold.
The implication also composes through intermediate graphs. It
offers a sufficient structural screen for the
[representative-family problem](history/V1.md#v1-002).

For example, consider mixed convolution, matrix and pointwise
graphs in which the large instance adds independent channel
groups. In exact arithmetic a zero-input extra group with zero
bias stays zero if all its operators preserve zero and there is
no cross-group state or normalization. The small graph then
has the retained group outputs. With an absolute Euclidean
tolerance, coordinate projection is nonexpansive. With a
relative Euclidean tolerance, the reference norm for the padded
instance is equal to the small norm, because the added
reference outputs are zero. The same proof applies to a finite
reference only if zero padding and projection preserve that
specified reference, including its rounding. This gives
elimination by group inclusion within a controlled family
whose ingress and egress satisfy the interface conditions.
All work, storage and traffic of the larger execution remain
charged. There is no assumption that a narrow implementation
schedules its operations in the order used by a wide one.

Two failures matter for architecture selection. If extra groups
have a large constant reference output, the mask can still
recover the small exact output but the relative error implication
can fail. For example, with references $1$ and $(1,M)$ and
tolerance $0<\epsilon<1$, the wide output $(1+2\epsilon,M)$
passes for $M\ge\sqrt3$, while its first coordinate fails
on the small graph. Equally, knowing a selector before the
writer's last read can make a wide graph cheaper than a narrower
graph which exposes its selector after that event. A
[late selection lower bound](#one-record-for-different-late-receivers)
provides a concrete obstruction. Tensor sizes, subgraph inclusion
and earlier arrival without an accounted holding path therefore
give no general exclusion rule. The usable order is on causal
interface restrictions that preserve output acceptance and
resource budgets.

### What changes in an archived matrix and vector route

The [GRN and FC2 comparison](history/V2.md#v2-001) supplies a two-sided
decision on its declared traces. Use the slower-ingress profile and
the parent's declared numerical tolerance. At 48,960 B and a deadline
of 2,778 ticks the raw route with the fixed row lease and first FC2 issue
dependency is outside its outer set. Its compulsory 48,384 B of raw
input and 768 B of destination already require 49,152 B. The three
static early-projection traces are inside the corresponding inner set
for those captures. They peak at 48,624, 48,848 and 48,960 B and finish
in 2,672, 2,672 and 2,688 ticks, respectively. Their compiled route
therefore supplies a feasible choice for the measured blocks at the same
resource and time limits. These ticks are from the service model.

Dropping the first-issue dependency reduces the raw lower bound to
48,384 B in the relaxation. This neither constructs a new raw schedule
nor excludes one. Thus the defensible choice is to retain the
early-projection option for these inputs and discard the fixed raw
route at this budget. Removing the raw-route hardware altogether would
require proving support on the full declared input family, including
fallbacks. Treat wider early projections and other layouts as alternative
plans when their costs and output obligations are matched.

The GRN traces validate the two-sided decision procedure on a mixed
matrix and vector route. The trace bound is a compulsory allocation
bound. The convolution packing argument is an information bound at a
physical interface. The first can resolve a candidate even when the
second is weak. Only the second in this comparison applies regardless
of the internal lowering as long as its interface assumptions hold.

### Joint removal of capacity and read service in an archived Wan cut

Use the [paced direct-convolution calendar](https://github.com/Vokerlee/tensor-inference-experiments/blob/7329297d78bef6e9f6f92e6c71873a45a713abb4/reports/statistics/2026-12-20-wan-subframe-last-read/README.md)
on the six captured frame spans. Keep the 128-tick spacing between
subframe intakes, prepared weights, order within each direct
reduction, paid FP32 feedback, and exact result under that arithmetic.
The same input and output obligations apply at both local read rates.
The task scope is the serial subframe model with a fixed unthrottled
producer. It does not cover changed arithmetic, arbitrary lowering
or earlier release inside a dispatch.

Take a common deadline of at least 3,568 model ticks. Start with a
12 KiB installed arena and 128 B/tick local reads. Both of these
reductions are feasible separately.

| Installed arena | Local read service | Result within the modeled deadline |
|---:|---:|---|
| 4,096 B | 128 B/tick | An [addressed direct schedule](https://github.com/Vokerlee/tensor-inference-experiments/blob/9e007de655121e06b6edb611ba39c9431492dd77/reports/statistics/2026-12-20-wan-subframe-addresses/README.md) finishes at 3,532 ticks. It uses one 1,536 B source slot, three 512 B result slots and the 1,024 B reserve. |
| 12,288 B | 32 B/tick | The archived slower schedule finishes at 3,568 ticks. An independent pool allocation described below fits within 11,264 B. |
| 4,096 B | 32 B/tick | [The compulsory intake bound](https://github.com/Vokerlee/tensor-inference-experiments/blob/e23c12bbce16bcad296be3f8eb4eb75e5c58cfc2/reports/statistics/2026-12-20-ingress-release-screen/README.md) requires at least 6,656 live bytes for any eligible split schedule. No placement can implement the two reductions together. |

For the slower schedule the live peak is 6,656 B, including the
1,024 B reserve. At every allocation event at most three 1,536 B
source portions and at most eleven 512 B result words can be
live. These are separate upper estimates obtained by giving each
kind all 5,632 nonreserved live bytes. Reserve fixed pools of those
sizes. Each slot can be assigned at compile time from the recorded
lifetimes using any free slot of the right pool. The fixed-size
pools need $1{,}024+3(1{,}536)+11(512)=11{,}264$ B including the
reserve. No movement or extra copy is needed for placement. This
is a conservative installed upper bound derived from the archive;
6,656 B by itself is only a live upper bound for that slow witness.
This model has no address-dependent bank contention.

The exclusion comes from the last reader and the compulsory intake
sequence. It persists despite granting relaxed timing inside the
cut, as long as a reader releases its source at dispatch completion.
In this restricted domain it is an architectural decision using
the same numerical route. Faster service unlocks a smaller arena.
Reducing width while keeping the arena is possible, but reducing
both is impossible. The 48-tick continuous intake is an independent
countercondition. Even with 128 B/tick reads the addressed direct
calendar needs 6,656 B there. The result therefore does not justify
an unconditional 4 KiB arena for a device that must support both
arrival profiles.

The [LTX disclosure comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/c2e8ece3449f28b353e81cf9d3a6412706e48348/reports/statistics/2026-12-20-ltx-disclosed-reader-frontier/README.md) needs the reader
descriptor to arrive during execution for its guarded advantage.
The [SANA compact lease comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/a3ed671d85d39dfd94fcacb4dd2719bf0bd72591/reports/statistics/2026-12-20-sana-skip-compact-lease/README.md) needs bounds on
recoding time and overflow before admitting a client. Neither
missing condition is needed for the restricted Wan result. Extending
Wan to a hybrid direct and Winograd device still requires a shared
acceptance test across arithmetic paths, charged prepared weights
and a banking model. The recorded Winograd peak cannot substitute
for those checks.

### When pacing moves storage to the producer

Separate production from admission. Let $P(t)$ count bytes already
produced and irrevocably live in a fixed stream order by time $t$.
Let $A(t)$ count bytes whose transfer to the consumer has completed
by that time. In a lossless byte-stream interface, if a byte can
leave the producer queue as soon as transfer completes, the queue
holds $P(t)-A(t)$ bytes. At least
$$
B_{\rm producer} = \max_t\{P(t)-A(t)\}
$$
bytes of installed capacity must be available to it over the
interval. A byte FIFO of that size suffices for the stated trace.
Whole-packet release, duplicate copies in transit, alignment,
other live values and service constraints can only require further
accounting. A shared physical arena is a different case. Its
necessary capacity uses the maximum of the *joint* occupancy
over time and requires one valid allocation. Adding two peaks
bounds installed space only when the two arenas are reserved
separately.

Apply this to a streaming producer with no pre-existing backing
for the frame, under the
[paced Wan comparison](#joint-removal-of-capacity-and-read-service-in-an-archived-wan-cut).
Suppose the producer still emits 32 B/tick from tick 0 through
144 of every frame. Pace acceptance to the three 48-tick windows
starting at 0, 128 and 256. At tick 128 the producer has emitted
4,096 B and the consumer has accepted only 1,536 B. The difference
of 2,560 B persists through tick 144 and then drains. Subsequent
frames start 640 ticks apart, so this queue clears before the next
frame. The byte FIFO is already an optimistic interface.

Under these conditions, a physically separate producer queue and
the 4,096 B paced consumer reserve at least 6,656 B together.
The continuous addressed direct schedule uses 6,656 B on the
consumer alone, with no added producer queue under the same burst
obligation. Pacing the fixed burst saves no installed storage for
these two separate arenas. It finishes at 3,532 instead of 3,408
model ticks in the archived calendars. This conclusion fixes the
two intake profiles and makes no claim about arbitrary arrival
orders. The producer queue and its occupancy are derived here
from the declared service rates. The archive did not execute
this producer queue.

**Interface implication.** A producer credit can change physical
capacity if it prevents generation of the packet until needed and
the producer does not have to retain an equally large substitute,
or if a previously allocated backing store serves the delayed
read without extending a conflicting lifetime. Compare against
the best consumer and producer schedules at the same deadline.
A compiler or ISA dependency can express a credit returned after
the last physical capture. Its receiver counter must cover every
reader and the captured representation must have reserved space.
The [Wan last-capture comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/565e9b9db2ef1b30956be643d398928c78451e4a/reports/statistics/2026-12-20-wan-last-capture-release/README.md)
documents a portion released before the next write with no change in
peak. It also shows why charging capture storage can erase a
putative gain. The [ConvNeXt producer comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/ed213aeb59508aa3838d1e3df08ceca5618b30d8/reports/statistics/2026-12-20-gradient-streamed-landing/README.md)
supplies an independent case of a changed producer order. Its
schedule assumes the producer can emit in that order without a
second materialized tensor, and observes different results
depending on backing service. These are precisely the additional
obligations needed before using a credit as an SRAM reduction.

### Peak during a change of representation

A smaller representation at the end of a read does not by itself
give a smaller allocation throughout the change. Suppose the last
consumer of raw $x$ has finished. The remaining graph can be served
from the exact real projection $Sx$ and its other inputs. A converter
consumes the $n$ raw words once in prescribed order, discarding each
after reading it. No output depending on it may leave the converter
for free. Assume freely assigned equal-width storage units, separately
reserved operand latches, arbitrary real linear updates and all real
input vectors. Let $w_x$ be the physical width of a raw word and
$w_s$ that of a coordinate of the projected state, in the same units.
After consuming $j$ words put
$$
r_j=\operatorname{rank} S_{:,1:j}.
$$

In this linear representation model at least $r_j$ state scalars
are needed at cut $j$. For any fixed unread suffix, the processed
prefix can vary over an $r_j$-dimensional output space. A state
with fewer linear coordinates merges prefixes with different
future required outputs. The raw suffix is independent and
its fixed layout still occupies $(n-j)w_x$. Hence the mandatory
storage profile, measured at cut boundaries, is
$$
M_j=(n-j)w_x+r_jw_s.
$$
This bound holds when unread raw addresses are reserved explicitly.
It does not cover plans that encode or consume the unread suffix
earlier, or that keep the projected contribution as a non-linear
finite code.

There is a matching representation at every cut. Choose the first
independent columns of $S$ in the given read order as a basis.
A new independent column appends a state coordinate equal to the
just-read raw scalar. For a dependent column, update the existing
coordinates by adding that scalar times the column's precomputed
coefficients in the prior basis. Linear dependence guarantees
that later basis columns have zero coefficients in this update.
The converter never needs more than $r_j$ coordinates at the cut.
Reserve the read latch and enough port and arithmetic service for
each update before overwriting or reclaiming the input. This
constructs an allocation in the pool of equal-width storage units
when a wider coordinate can use any compatible set of units.
Packing, contiguous bank placement, intermediate update storage and
the final physical basis transform have additional costs. Finite
arithmetic equivalence is a separate condition. Rewriting a
floating-point reduction in another basis can change the answer.

The maximum extra space above the original raw allocation at
these cuts is
$\max_j(r_jw_s-jw_x)$, including $j=0$. Thus final rank alone
cannot predict whether the change fits. For instance let the
projection add two independent pairs and let the projected coordinate
width be twice the raw width. Reading the first word of each pair
before the second gives prefix ranks $1,2,2,2$ and needs two raw
word widths of extra space. Reading each pair consecutively gives
$1,1,2,2$ and needs only one word width of extra space. Both
end at the same size. This example preserves each pair's order
and is exact for nonnegative small integers with a sufficiently
wide accumulator. An imposed producer or matrix issue order may
exclude the lower-peak alternative.

**Connection to the archive.** The [GRN projection service](https://github.com/Vokerlee/tensor-inference-experiments/blob/e3e28f34bc60835875f3a2959b30b15c1f4d6812/reports/statistics/2026-12-18-grn-retention-service/README.md)
holds the raw input through certification and charges pair scratch,
early matrix issues and the late merge. The [common-arena replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/5526dfe20feebb5a14921cac6433ac92191a60f8/reports/statistics/2026-12-19-grn-common-arena/README.md)
shows when a smaller head representation releases space early
enough to matter. The rank profile above provides a lower bound
for a different, explicitly streamed linear converter. It does
not certify the archived nonlinear normalization or its finite
arithmetic. To justify a new accelerator path, identify a
small structured projection with cheap column updates, prove its
receiver equivalence and compare transition peaks. For a dense
basis, applying a column can touch every retained coordinate;
the operation count, coefficient traffic and state writes can
erase the capacity or timing advantage.

### Live rank when a linear receiver can emit early

This is the finite ordered version of the
[time-varying linear realization theorem](../../literature/papers/1998-dewilde-time-varying-systems.md).
We use it as an established real-state lower bound. The
[matched finite-domain separation](COMPOSITION.md#what-a-linear-realization-can-certify)
shows which quantities must be added to infer a bit budget.


Let $y=Ax$ be an exact linear receiver. Independent inputs
$x_1,\ldots,x_n$ arrive once in a chosen order, with no reread
or feedback of emitted outputs. Assume the legal input domain
contains an open product in the input coordinates. At a cut
after $j$ captures let $U_j$ contain output rows that have
not yet been emitted. In particular every row needing a future
input is in $U_j$. A linear record for future output must have
at least
$$
r_j=\operatorname{rank} A_{U_j,1:j}
$$
real fields at that cut. If an encoder has smaller rank, its
kernel contains a prefix change that alters an outstanding
output. Both histories can share the next inputs, so the
decoder could not produce both required outputs. This
argument applies to any decoder after the linear record.

The bound is attainable at the cuts without a service limit.
Keep coordinates of the accumulated contribution to $U_j$ in
a basis of the corresponding prefix column space. To update,
recover that contribution from its coordinates, add the next
column times its input, emit the selected ready rows, and
express the remaining components in the next basis. The
transition need not fit in $\max_j r_j$ physical fields.
Operand latches, bank access, coefficient traffic and the
prescribed time to deliver each output are separate obligations.
The result extends the
[streamed projection bound](#peak-during-a-change-of-representation)
to receivers whose rows can leave the live set. Assuming a row
is free before its last recipient has captured the result is
valid only when that capture is guaranteed at the stated cut.

**Local Winograd inverse.** For a spatial F(2,3) inverse,
write the two-by-four one-axis synthesis using columns
$e_1,(1,1)^\top,(1,-1)^\top,-e_2$. Here $e_1,e_2$ are the
two unit vectors. Each of the 16 transformed products has a
column in the two-dimensional synthesis equal to the tensor
product of the two relevant one-axis columns. Each spatial
output depends on nine distinct transformed products. Of
the three one-axis columns supporting either spatial
coordinate, any two are linearly independent. Immediately
before the last required product for the *first ready* output,
the other eight required products have arrived and no output
has been emitted. By excluding the row of the missing
product one can select a two-by-two subset of products whose
four columns form a basis for the four spatial outputs.
Thus the live rank is at least four at some cut in every
serial product order. Four spatial accumulators attain this
input-dependent state size by adding each arriving product
to its affected outputs and emitting those whose support is
complete. For $N$ independent lanes the lower bound is $4N$
real fields. One may realize the independent-coordinate
hypothesis with an invertible input transform, independent
input channels and filters whose transformed entries are all
nonzero in a diagonal channel mapping.
For a restricted operand family the rank test must use its
reachable prefix variations.

This gives a concrete reason to test a local inverse near a
matrix result buffer. It can replace an interface carrying
sixteen product vectors per tile with one carrying four
completed spatial vectors. The idealized stream needs four
accumulator vectors. A tile-atomic capture reserves all sixteen
product vectors. It also incurs up to four accumulator updates for
one product. The direct update recipe has 36 destination
updates per tile because the one-axis support sizes are
$1,2,2,1$. Four first updates can initialize their destinations,
leaving 32 vector additions. A single destination-write
service needs at least 36 slots per tile for this recipe,
even with free reads and arithmetic. Counting only its four
live fields therefore misses a throughput cost. A factored
inverse can have another update count and another buffering
requirement. The [archived composed
calendar](SERVICE.md#a-transform-service-threshold-for-a-local-inverse)
charges a different separable implementation. Its service
threshold cannot be reused for these streaming updates.
Both routes still need an explicit finite-arithmetic check:
reordering the FP32 additions can change the spatial result.

### A four-vector Winograd inverse with two update banks

The live-rank lower bound can be met without the 36 writes
of the direct update recipe. Use row-major transformed
products $m_{ij}$ for $i,j\in\{0,1,2,3\}$. A product is an
$N$-lane vector. Define the two-component horizontal output
of transformed row $i$ by
$$
h_i=(m_{i0}+m_{i1}+m_{i2},\ m_{i1}-m_{i2}-m_{i3}).
$$
The required spatial rows are $h_0+h_1+h_2$ and
$h_1-h_2-h_3$. Keep two vector pairs $P,Q$. Form $P=h_0$
and $Q=h_1$ during the first two transformed rows. Change
basis to $P=h_0+2h_1$ while preserving $Q=h_1$. Accumulate
row 2 directly into $Q$, subtracting the horizontal
contribution of each product. With $Q=h_1-h_2$, emit
$P-Q=h_0+h_1+h_2$. Then subtract the horizontal contribution
of row 3 from $Q$ and emit $Q=h_1-h_2-h_3$. The changed
basis lets each product in the last two rows modify just
one state pair.

This uses 28 destination updates including four
initializations. Each of the four horizontal rows takes six
updates, and two basis updates and two reconstruction updates
add four. With a scale-by-two fused add, it uses 22 vector
additions or subtractions and two fused operations, besides
the initializations. The two reconstructed vectors can use
their old $P$ slots before transfer. This accounts for them
even if the hardware can forward the result to the receiver
without an intervening write. All counts concern this specific
recipe, with no lower bound claimed on updates over all
possible factorizations.

A schedule with one transformed product per tick is possible
in a model with two independent state banks. Assign one bank
to each horizontal coordinate of both $P$ and $Q$. In the
table, subscript $k$ denotes the coordinate within a pair
and the listed exceptional step runs with the regular update
for that product.

| Product received | Regular update | Extra update on the other bank |
|---|---|---|
| $m_{13}$ | Subtract from $Q_1$. | Set $P_0\leftarrow P_0+2Q_0$ after $Q_0$ completed at $m_{12}$. |
| $m_{20}$ | Subtract from $Q_0$. | Set $P_1\leftarrow P_1+2Q_1$ after $Q_1$ completed at $m_{13}$. |
| $m_{23}$ | Add to $Q_1$. | Set $P_0\leftarrow P_0-Q_0$ after the row-2 contribution to $Q_0$ completed at $m_{22}$. |
| $m_{30}$ | Subtract from $Q_0$. | Set $P_1\leftarrow P_1-Q_1$ after the row-2 contribution to $Q_1$ completed at $m_{23}$. |

Regular updates use at most one write per bank per tick.
The exceptional steps also fit if each bank can source both
register operands in its tick, and the compute and forwarding
paths retire dependent updates at this cadence. The four
registers occupy 2 KiB at $N=128$ in FP32, before latches and
output staging. The model requires a separate product latch
and timely transfer of completed outputs so the next tile can
reclaim the four slots. For direct accumulation, 36 updates
per 16 products exceed the 32 writes that two banks can serve
in a steady 16-tick tile period, even if some updates are
delayed within or between tiles. This exclusion is for the
priced direct recipe with all destination writes. Additional
bypass or another factorization requires its own count.

**A finite exactness domain.** For each lane let all
$m_{ij}=2^e z_{ij}$ with integer $|z_{ij}|\le B$ and a common
exponent $e$ for the tile in that lane. All intermediate
integer coefficients in the streamed recipe stay within
$9B$ in magnitude. The basis term is bounded by
$3B+2(3B)=9B$; after row 2 the magnitude of $Q$ is at
most $6B$ and after row 3 at most $9B$. Reconstruction equals
the sum of three horizontal terms of magnitude at most $3B$
each. If $9B\le2^{24}$ and the scaled values stay in the
normal FP32 range or are zero, each operation is exact in
value under correctly rounded FP32 with the specified fused
operation. The same bound covers the ordinary separated
inverse on these input products. This gives a common exact
receiver for the two local implementations on the declared
domain. It does not imply that different matrix lowerings
produce identical $m_{ij}$ or agree after upstream rounding.
A signed-zero-sensitive contract needs its own check.

The construction applies more broadly to a separable
synthesis whose outer transformed rows feed separate output
rows and whose two interior rows have cheap axis coefficients.
Choose a stored linear combination that cancels the later
interior row, update the other stored pair, and invert that
basis change once the first output row is ready. This retains
the independent receiver directions through the transition.
A different synthesis may require costly coefficients or a
larger value range in that basis. Those two conditions
separate a useful change of basis from a rank-only storage
claim.
