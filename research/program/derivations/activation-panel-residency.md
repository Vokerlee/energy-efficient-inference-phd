# When narrower activations change panel residency

**Series.** [Service](../SERIES.md#service)

**Status.** Conditional allocation test and software counterexample.

**Basis.** Consider the [early packet](../../../notes/core/two-activation-scales-on-one-integer-dot.tex)
under a conditional signed INT8 matrix interface. Compare it with a
256-byte signed A8 record with one two-byte scale. Both require 256
bytes of expanded matrix input per row and reduction group. The
program must first admit each representation against the same
downstream requirement. Equal arithmetic width does not imply
equal quality.

**Allocation.** Use two separate 2 MiB stores, one shared by both
arguments and one for results. A reduction group has 256 channels
and 128 outputs. Each W8 panel and its 128 FP32 scales occupy
$F=256\cdot128+4\cdot128=33{,}280$ bytes. Keep all $R$ rows
of FP32 partial sums in result memory. With $G$ simultaneously
resident full groups and $b$ bytes per activation record, the
packed arrays must fit the argument and result capacities
$S_A$ and $S_R$. With no padding the conditions are

$$
4\cdot128R\le S_R,\qquad G(F+bR)\le S_A.
$$

At $R=4096$ the results exactly fill $S_R$. A group takes
1,090,048 argument bytes for $b=258$ and 565,760 for $b=130$.
At this row count only the latter admits two or three complete
groups. Neither admits four. This counts records at rest, with
no further reservations for scratch, a wide copy or bank alignment.

**Compiler control.** The number of groups in a product need not
equal the number resident. Visit groups in the original reduction
order, and within each group process two chunks of 2,048 rows.
Each of two alternating A8 slots can reserve even its own W8
panel. Together they take $2(F+2048\cdot258)=1{,}123{,}328$
bytes. Reuse the weights across the two chunks or charge any
reload. Each output receives the same sequence of scaled group
updates as in the full A8 schedule if the partial sum survives
with the same rounding. No A4 approximation is required to meet
this capacity test. This control assumes independent row
conversion, legal chunk boundaries and adequate access to the
result store. It does not prove that either schedule hides loads.

**Limit.** If the only producer sends two 128-value
BF16 beats per group and row, both converters still need those
beats. The record shrinks traffic only on links carrying it in
packed form. For a common packed link with bandwidth $B$ bytes per
tick and $T$ available ticks, let $H$ count other compulsory bytes
over the same interval. For $D$ records the interval

$$
H+130D\le BT < H+258D
$$

rules out A8 on that link and passes the byte test for A4.
This is necessary capacity accounting. It gives no schedule for
conversion, expansion, scale delivery or accumulation. If a
residual reader already keeps the same wide tensor and a timed
read can feed conversion at issue, include that route before
assigning a compulsory packed transfer. If it is a different
tensor, charge its lifetime separately. A device decision needs
a surviving deadline or access restriction after these controls.
