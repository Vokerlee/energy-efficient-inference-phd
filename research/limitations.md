# Where a conclusion changes

[Research map](README.md) · [Derivations](results.md) · [Applications](applications.md)

## Mathematical counterexamples

| Tempting inference | Test that breaks it | Consequence |
|---|---|---|
| A locally minimal summary suffices at every step. | In the [two-cut example](../notes/core/decision-memory-across-cuts.tex), restricting the second state forces extra bits upstream. | Exhibit one update sequence that realizes the claimed widths together. |
| A continuous-domain lower bound applies to encoded data. | For the [maximum test](../notes/core/observation-work-and-bits.tex) restricted to zero and one, a threshold on the sum detects any one using a single field. | Check that the input set contains the patch used in the proof. |
| Cross rank alone sets the leading bit cost. | In the [rectangle example](../notes/core/matrix-threshold-memory-profile.tex), fix the prefix rectangle and future segment. Moving the radius from 1/2 to 3/2 changes the coefficient from two to one. | Check which sides of the threshold can be reached. |
| A matrix spectrum determines the best storage or update precision. | [Permuting inputs](../notes/core/matrix-order-and-vector-receiver.tex) changes peak state counts. Even matching cross spectra can leave [different rounding limits](../notes/core/retained-directions-and-roundoff.tex). | Declare both the order and the actual representation. |
| Knowing that two panels share an input determines the cost of a late choice. | The [panel construction](../notes/core/optimal-memory-and-interaction-duration.tex) needs the sum of both bit budgets up to a constant. Rotated copies give identical norm tests. A sparse unit-ball alphabet can also erase the difference. | Determine which combinations of panel summaries can actually be reached on the same input. |
| The rank of the raw weights determines the best hint. | In the [four-panel test](applications.md#panel-hints), subtracting a mean changes the visible directions. Even a rank tie can hide different finite alphabets. | Verify the legal downstream contexts and count reachable input combinations before choosing a field width. |
| A component removed by normalization can always be discarded. | In the [internal selector](applications.md#activation-routing) it breaks a tie between branches that can later diverge. Forcing all offsets to be equal removes its role. | Check both reachable choices before selection and the differences possible afterwards. |
| The undirected graph of distinguishable branches determines optimal memory. | With the same single edge, [two tail sets](results.md#directed-margins) give quadratic and cubic state counts. | Keep the direction and size of each difference and specify whether the branch itself must be reproduced. |
| If each pair can share a shifted counter, the whole group can too. | In the [three-row example](results.md#joint-compatibility), each pair works at tolerance three, but three required shifts around a cycle would add at least three to the starting level. | Check for a single set of offsets satisfying every context. For already fixed offsets, pairwise checks suffice. |
| Counting the conflicting endpoint pairs determines memory. | For the [square and clipped log ratio](results.md#monotone-receivers), both conflict regions have area proportional to the stream length. One needs bounded storage and the other needs a growing number of bits. | Account for the number of corners needed to cover the region within the available steps. |
| Early knowledge of a normalizing factor necessarily changes the order of storage. | For [one RMSNorm coordinate](results.md#normalization-context), every allowed set of positive side norms gives the same order of worst-case storage whether the side norm arrives early or late. | Separate timing from changes in input support. The result excludes jointly varying coordinates and average cost. |
| Separate ranges determine the cost of a joint decision. | For the [same two row ranges](results.md#decision-directions), a square and its diagonal give different leading memory costs after RMSNorm. Even on the square, a box can include combinations absent from a state. | Distinguish the joint alphabet, realizable histories under a label and the enclosure on which its answer must hold. |
| Joint and local dimensions alone settle every schedule. | With the [same scalar gate and vector](results.md#cyclic-reductions), one complete visit to the scalar group first can reduce the dimension needed while reading the vector. | Check which gate values are still reachable when the high-dimensional group is processed. |
| Substituting any representative with the same decision directions preserves the answer. | In the [zero-score example](results.md#conditional-order) a later input can make the representative score vanish even though the original sign was forced. | Carry the required signs through neighborhoods of zeros and check the remaining problem before discarding the past. |
| An order that minimizes the fixed-margin exponent remains best as accuracy increases. | In the [two-group comparison](results.md#resolution-between-visits) the orders tie at fixed margin, but their leading costs separate when the margin shrinks at an intermediate rate. | State the dependence of the margin on length and verify which differences the remaining queries can expose. |
| Unfinished products always require retaining their first factors. | In the [shifted product example](results.md#one-residual-test) removing the last residual leaves a positive score, so one constant answer suffices. | Establish which output differences the actual continuations can expose. Check the slope bound and the grid of the last input. |
| The list of cut ranks suffices to choose the order. | Two orders of the [same quadratic score](results.md#quadratic-decisions) have all three ranks equal to one. One needs an extra power of precision and the other only a logarithmic factor in states. | Check the offset that remains after shifting the active input, including its variation where the slope vanishes. |
| A nonsingular patch always determines the entire memory cost. | In the [zero-slope example](results.md#moving-decision-boundaries) every regular patch misses a logarithmic factor in states. | Find an upper bound on the whole input set. Look for contributions from disjoint scales. |
| One full counter is always needed for each independent input direction. | At terminal additive error $n/3$ [two independent counts](results.md#parallel-counts) need only linear width. | State the error and the horizon. An estimate at every prefix would need a separate argument. |
| A label sufficient for the final comparison also supports an earlier precision choice. | With [two unseen symbols](results.md#commitment-and-fallback) a common observed prefix can already force incompatible actions. With one unseen symbol the same comparison is feasible. | Specify the last irreversible action and charge the information required on rejection. A policy allowed to abstain has a different objective. |
| A temporary can be overwritten when its producer finishes. | In the [short reduction](results.md#last-read), tile seven reopens at tick 15 while its vertical consumer holds the pair through tick 33. | Account for every reader, service queue, and access port. A longer matrix reduction can remove this hazard. |
| Equal codes identify the original error. | A [code cell](../notes/supporting/finite-code-cells-and-receiver-ambiguity-20261218.pdf) can contain originals requiring different answers after a common continuation. | Find an observable distinction before release, retain more information or use a safe fallback. |

## Limits of representative graphs

A graph can be the hardest at one memory capacity and irrelevant at
another. The [three-graph example](results.md#representative-graphs)
requires every graph for exact coverage. A smaller subset can give a
one-sided bound when the designer allows extra transfers. That allowance
does not relax accuracy or prove that a new, unseen graph is covered.

## Experimental limits

- **Eligibility and cost.** In the [matrix comparison](applications.md#matrix-decisions)
  a zero-cost perfect answer sometimes fails to improve the schedule. That
  rules out a benefit from better observation alone within that action set
  and resource model. Changing the available actions requires a fresh control.
- **The best fixed alternative.** A constant first panel matches an adaptive
  choice on the [SANA capture](applications.md#panel-order). A different
  distribution could distinguish them. This capture cannot.
- **Transfer.** Optimizing a policy after seeing held inputs answers a
  feasibility question. [Freezing it before replay](applications.md#shared-activations)
  tests whether the decision rule transfers.
- **Physical interpretation.** Bytes, transaction counts, modeled ticks,
  software timings, measured device latency and energy are separate outcomes.
  Use [comparison rules](../notes/supporting/fair-optimization-comparisons.pdf)
  to identify the missing control before making a broader claim.

## Reading a negative result

Record the admissible alternatives, information available by the deadline,
quality criterion, resource limits and evidence population. A failed
implementation excludes that implementation in the recorded conditions.
An exhaustive optimum can exclude an entire specified menu. A mathematical
impossibility requires a proof over the stated class.
