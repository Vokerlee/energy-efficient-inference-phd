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
