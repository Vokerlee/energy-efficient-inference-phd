# Research notes

Independent pieces of theory, comparison principles, research methodology and
grouped observations about neural workloads, for reuse in research and
publications. Each note keeps its context, assumptions, definitions, supporting
reasoning, evidence limits and references in one standalone LaTeX source.
Related observations belong together; an individual measurement normally stays
in its experiment report or model record.

## Core

**What must an accelerator remember to decide whether a cheaper computation
will keep the final output within tolerance?**

Consider an activation that is about to leave a buffer. The accelerator
could keep a short summary, use a lower precision for a matrix product,
or preserve more data until it knows how the result will be used. A later
sum can cancel an error, and a normalization can change its effect.
The five notes below follow that decision from the graph to the bits
in a streaming accumulator.

| Read in order | What the argument establishes |
|---|---|
| 1. [Decisions across a graph](core/decision-memory-across-cuts.pdf) · [TeX](core/decision-memory-across-cuts.tex) | Two histories can share a state only if each common future permits a common answer. A summary must also support the next update. Minimizing each stage separately can fail. |
| 2. [Work before storage](core/observation-work-and-bits.pdf) · [TeX](core/observation-work-and-bits.tex) | A short answer can require substantial computation before the input disappears. A maximum reduction gives a tight storage bound under a restricted set of operations. |
| 3. [Memory for a matrix decision](core/matrix-threshold-memory-profile.pdf) · [TeX](core/matrix-threshold-memory-profile.tex) | The remaining matrix columns determine which directions can still interact with the prefix. Reachable threshold crossings determine the leading bit cost as the decision band narrows. |
| 4. [Order and the receiving operation](core/matrix-order-and-vector-receiver.pdf) · [TeX](core/matrix-order-and-vector-receiver.tex) | The same matrix product can require different amounts of state under two input orders. The difference depends on the norm tested downstream. |
| 5. [Precision of retained directions](core/retained-directions-and-roundoff.pdf) · [TeX](core/retained-directions-and-roundoff.tex) | For a specified update, alignment across steps changes the rounding precision needed even when every cross block has the same singular values in both examples. |

The first two notes define what the decision requires and what the encoder
can compute. The last three isolate memory, order and precision under
different assumptions. A bit bound alone does not establish a cycle saving.

## Others

| Topic | Question | Notes |
|---|---|---:|
| [Decision memory in tensor graphs](others/foundations/README.md) | What information must survive the loss of an input? | 28 |
| [Representation and arithmetic](others/arithmetic/README.md) | What can the operand format represent exactly? | 33 |
| [Rounding and error propagation](others/rounding/README.md) | Which error components can reinforce or cancel? | 44 |
| [Convolution and matrix algorithms](others/convolution/README.md) | How does the lowering affect what must be carried through the matrix operation? | 14 |
| [Observations and encodings](others/observation/README.md) | What can a controller know before it commits to an operation? | 30 |
| [Decisions and continuation](others/decisions/README.md) | Which later decisions can still be implemented? | 19 |
| [Precision and numerical feasibility](others/precision/README.md) | When does one numerical choice dominate another? | 29 |
| [Scheduling and service](others/scheduling/README.md) | When does a feasible operation fit the schedule? | 17 |
| [Retention and capacity](others/retention/README.md) | What occupies the storage while a decision is pending? | 31 |
| [Attention, normalization and nonlinear operations](others/receivers/README.md) | Which features of the downstream operation determine a safe error bound? | 23 |

### Earlier notes and methodology

| Note | What it explains | Files |
|---|---|---|
| Scaling granularity, range and quantization resolution | Integer resolution versus floating exponent range; conditional binary-scale FP8 rounding invariance, its boundary cases and the separate cost of scale groups inside physical reductions. | [PDF](scaling-range-and-resolution.pdf) · [LaTeX](scaling-range-and-resolution.tex) |
| A controlled search process for inference optimizations | Evidence gates, stronger baselines and arithmetic controls; observation-to-decision reasoning, negative outcomes and reopening conditions; combined contributions and evaluation of the search method itself. | [PDF](optimization-search-methodology.pdf) · [LaTeX](optimization-search-methodology.tex) |
| Generative inference: workload scope and optimization relevance | Pinned SANA/LTX whole-request profiles, decoder versus denoiser relevance, temporal causality and chunking, and shared activation consumers; exact evidence boundaries. | [PDF](generative-workload-scope.pdf) · [LaTeX](generative-workload-scope.tex) |
| Winograd and im2col: a hardware comparison contract | Common output regions, multiplication and fixed-block issue counts; tails, transforms, quantization placement, filter expansion, reuse and bank/buffer obligations. | [PDF](winograd-im2col-hardware-comparison.pdf) · [LaTeX](winograd-im2col-hardware-comparison.tex) |
| Principles for comparing inference optimizations | Matched quality/resource contracts; representation versus physical traffic; whole-workload relevance; combined-cost interactions and capacity-driven receiver reuse; strong controls and negative results. | [PDF](fair-optimization-comparisons.pdf) · [LaTeX](fair-optimization-comparisons.tex) |
| Activation-error direction and matrix-output error | Why equal activation-error norms can produce different matrix-output errors; the Gram-matrix identity, reinforcement and cancellation, spectral bounds, and cross terms between finite reduction blocks. | [PDF](activation-error-direction.pdf) · [LaTeX](activation-error-direction.tex) |
| Systematic and random components of propagated error | How mean error and centered fluctuations propagate through fixed linear maps; cross-covariance terms, directional versus RMS gains, normalization, and the assumptions behind linear versus square-root growth. Includes a first-order network interpretation and literature references. | [PDF](systematic-and-random-error-propagation.pdf) · [LaTeX](systematic-and-random-error-propagation.tex) |


Notes distinguish established theory, conditional reasoning, measured properties
of specific configurations and proposed methodology. An identity, reflection or
small experiment does not establish a new algorithm, general model behavior,
preserved task quality or energy savings. Check the evidence scope before reuse.

## Build

Run from this directory with `latexmk` and `pdflatex` installed:

```sh
make
make activation-error-direction.pdf
make core/observation-work-and-bits.pdf
make clean
```

PDFs are written beside their sources. Auxiliary files stay in `build/`.
`make clean` removes generated PDFs as well as auxiliary files; run `make`
again to regenerate them. Published sources and their compiled PDFs are tracked.

## Reuse

Use the source linked in the index to reuse a derivation, methodological rule or
grouped observation together with its definitions and assumptions. Retain the
citations supporting reused results and
distinguish them from the note's own derivations and examples. Each source embeds
its bibliography so it can compile independently. Update this index when adding
a note; describe its precise content so related results can be found quickly.

Keep raw statistics and model-specific reproduction details in the experiment
repository. Private goals, plans and unapproved architecture details stay outside
published notes. The notes support the search for useful dissertation results;
maintaining them is not a substitute for that search.
