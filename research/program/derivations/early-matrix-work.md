# Which matrix work is safe before the activation scale is known?

**Series.** [Family](../SERIES.md#family)

**Status.** A constructive answer for one class of late decisions.
The program preserves a specified quantized result. An addressed
weight write is a conditional option. The current evidence favors
testing the compiler rule first.

**Basis.** [Numerical profiles](../../../notes/core/two-read-widths-for-one-activation.pdf) ·
[Grouped choices](../../../notes/core/speculating-on-the-scale-of-a-matrix-input.pdf) ·
[Issue theorem](../../../notes/core/moving-matrix-issues-before-an-activation-scale.pdf) ·
[Refill theorem](../../../notes/core/when-a-weight-refill-needs-an-address.pdf) ·
[Whole projection](../../../notes/core/what-remains-after-all-output-panels.pdf).

**Limit.** Exact equality to a fixed integer projection, address
schedules chosen by the scale, local lane conversion and an explicit
model of weight access. Actual useful overlap and the quality of
the chosen quantizer are separate questions.

## The claim to test

A vector reduction fixes how to round activations for a matrix reader.
Some activations are already available. Determine how much work must
remain after the reduction, even if a compiler prepares results for
several futures. Derive when to prepare them and whether a hardware
change improves on the best ordinary program.

The graph matters twice. First, the reduction determines which
numerical answers are still possible. Then the producer, other
readers and the next matrix operation determine which resources
are actually free. An identical projection can justify opposite
choices when these neighbors change.

## How to apply the method

1. **Fix the observation.** Specify the conversion including ties,
   the final accumulator, the inputs still unseen and every
   other reader. With an exact accumulator all identical
   downstream operations preserve equality, including nonlinear
   ones. An additional [bypass](../../applications.md#reversible-taps)
   can require the original activation. A changed observable
   [can erase an apparent advantage](../../applications.md#context-expansion).
2. **List the possible answers, not just the input size.**
   For a prefix normalized to [−7,7], only exponent distances
   zero through three can yield a nonzero digit.
   A fifth case returns zero. The 29 profiles for one BF16
   element over these conversions cost five bits with direct
   fixed-width labels. If a reader sees only a projection,
   check whether it distinguishes these profiles before claiming
   necessity. A row-rank test suffices at the full output.
3. **Choose the resource to price.** Across positions, the number
   of independent spatial corrections depends on how channels
   share the late decision. Under a local matrix instruction,
   count independent scalar functions of each channel in the
   union of the programs for a subset of replies. These are
   different tests. The instruction proof still applies to
   one output panel with fewer outputs than inputs if every
   channel is visible.
4. **Compile a common prefix.** For an input spanning at least
   two tiles, let K be the issue width and c the number of
   channels in the last tile. If 4c ≤ K, assign c different
   channels to each possible distance. Use one issue before
   disclosure. Retain the output. Afterwards omit the matching
   group, correct the other groups using digit differences
   and include untouched channels. This saves one late issue
   for every outcome. At 4c > K one early issue cannot guarantee
   this saving. The [full allocation](../../results.md#one-early-issue-for-four-scales)
   handles different target budgets by outcome.
5. **Price the same schedule.** Try an existing addressed
   write, an ordinary longer load, more prediction records
   and early preloading before proposing a new destination.
   Check the source of the early slots. A prediction that
   delays availability of the scale may merely move the stall.
   Include the operand generator, return read, queue and
   final consumer before changing a product design.

## Why these prices cannot be substituted for each other

The finite storage question counts distinct response functions.
The [continuous result](../../results.md#simultaneous-interface-widths)
gives an analogous high-accuracy width under Lipschitz and
definability assumptions. Integer rounding violates continuity.
The finite result has its own proof. Likewise an optimal number
of correction directions is not an issue count.

| Observation | Conclusion that fails | Decisive control |
|---|---|---|
| A common scale and independent channel scales both need 29 profiles per element under full observation | Their best repair programs cost the same | For 64 channels, four choices and sufficiently many independent differences, the costs are 48 and 64 adaptive terms |
| A forecast reduces late work | One early issue always covers the rounding uncertainty | At K256 the four-choice guarantee holds at 320 channels and fails at 321 |
| Corrected outputs agree | Predicting earlier is always useful | The fully occupied serial producer gives the same 1568 issues |
| A selectable slot saves 32 ticks against a software control on one panel | Ten panels save 320 ticks | One cold store gives a shared maximum saving of 32 in that example |

## What survives comparison with established methods

[Flexpoint](../../../literature/papers/2017-koster-flexpoint.md)
predicts a plausible exponent.
[Delayed scaling](../../../literature/papers/2026-nvidia-delayed-scaling.md)
uses past maxima to cast the current tensor. Replacing the contract by
one of those rules removes the need to recover the current
maximum exactly. Under the fixed current-scale contract, a
prediction followed by replay is a legitimate competitor.
It can beat a balanced assignment on a favorable trace.

[Sequential function coding](../../../literature/papers/2016-wang-sequential-coding.md)
already separates a common preparation from a later update.
That distinction and counting different responses are established.
A communication rate permits arbitrary encoders. It has no
K-lane issue, destination loss or common deadline. Equal
information costs with unequal issue or repair costs show why
the former alone cannot answer the instruction question.

The specific result here is the equality between a bound from
the independently required conversions and a realizable schedule
of signed digits for all four late budgets. A separate eviction
argument prices an ordinary loader even when it can reorder
panels and spend an extra transfer. An existing construction
with exactly these liberties and the same bounds would subsume
the corresponding result. A better program under the same
rules would contradict the proof. A machine performing free
mixed-channel processing would instead change the model.

## What to decide from the evidence

[MobileNetV2](../../applications.md#mobile-scale) tests arithmetic
at fixed output owners. The shape was selected deliberately.
One input verifies equivalence to the delayed quantizer. It cannot
establish an accuracy distribution, realized idle interval or
service gain. The later scheduling choices use that trace.

[Full cost](../../applications.md#cold-projection) gives a rejection
test before another model run. With one serialized weight store,
first credit all ordinary preload. In the proved regime let D
be the optimal ordinary remaining horizon and Δ the derived
advantage in ticks. If unavoidable extra work on the critical
path costs at least Δ, reject the proposed write capability.
Even with zero overhead and unchanged surrounding work, a
whole-path fractional saving cannot exceed Δ/D. The illustrated
ten-panel case has a 1.31% ceiling at the longer window and zero
advantage at the short cold window. This does not justify a
dedicated MobileNetV2 extension.

[Double buffering](../../results.md#when-ordinary-overlap-is-optimal)
already removes the advantage at 140 early ticks if both ports
can operate concurrently. This is an analytical control. The
next discriminator is whether that service is legal. Freeze the
ports, simultaneous consumers and the observable result first.
If the ordinary program covers the useful window, retain the
compiler method and drop the proposed hardware advantage for
that class. If a gap survives, test its predicted sign on an
independent service trace before investing in a simulator.
