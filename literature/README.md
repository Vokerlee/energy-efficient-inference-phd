# Literature reviews

[Dissertation map](../research/program/README.md) · [Findings and limits](../research/program/SYNTHESIS.md)

[Research map](../research/README.md) · [Theory](../notes/README.md#core) ·
[Topic reviews](#topic-reviews) · [Paper index](#paper-index)

Start with the claim you want to check. The links open reading records with
primary sources, scope and qualifications. The comparisons below identify
what has to be established separately for an accelerator.

## Foundations

| Question | Existing result or method | What remains to specify |
|---|---|---|
| Can two observations support the same decision? | [Blackwell](papers/1953-blackwell-comparison-experiments.md) compares information through decision problems. [Vu](papers/2018-vu-computational-sufficiency.md) studies sufficient reductions. | Admissible answers, future queries and the work of observing a live tensor. |
| Can a summary be updated? | [Kam et al.](papers/1993-kam-exact-state-minimization.md) require transition closure for compatible states. | Which histories can occur under the input schedule and which updates the device can execute. |
| What if either answer is allowed near a boundary? | [Novak and Woźniakowski](papers/1992-novak-relaxed-verification.md) study two-tolerance verification. | The candidate, retained side information, measurement class and timing. |
| What is the smallest real state of an ordered linear computation? | [Dewilde and van der Veen](papers/1998-dewilde-time-varying-systems.md) characterize minimum state dimensions by past-to-future Hankel ranks. | The finite operand domain, receiver tolerance, transition cost and service availability. |
| Can one basis keep shared coordinates through successive cuts? | [Carlsson and de Silva](papers/2010-carlsson-de-silva-zigzag-persistence.md) describe interval decomposition of chains of linear maps. | Which state spaces are feasible, how to form retained coordinates and which banks can serve them on time. |
| Can one timed region replace another under correlated arrivals? | [Baccelli et al.](papers/1992-baccelli-synchronization-linearity.md) give the max-plus input/output model. | The admissible release skew, shared-resource crossings and a common receiver contract. |
| Which coordinates interact across a cut? | [Bella et al.](papers/2013-bella-nested-product.md) and [Pernet and Storjohann](papers/2018-pernet-quasiseparable-generators.md) give structured matrix representations. | Reachable crossings of a particular threshold and the precision needed over successive updates. |
| How costly is a short answer? | [Safran et al.](papers/2023-safran-maximum.md) study maximum approximation with depth and width constraints. | A bound for the actual encoder operations, input domain and storage convention. |

## Closest comparisons

| Prior approach | Comparison to make |
|---|---|
| [Sequential coding for computing](papers/2016-wang-sequential-coding.md) | Match receiver placement and late update. Check which request partitions the score computation can produce before the sender discards data. |
| [Functional scalar quantization](papers/2011-misra-functional-scalar-quantization.md) and [task-based quantization](papers/2019-shlezinger-hardware-task-quantization.md) | Match the error criterion. An average distortion can leave a rare unsafe action undetected. |
| [VS-Quant](papers/2021-dai-vs-quant.md) and [FlexiQ](papers/2026-kim-flexiq.md) | Account for scale selection, offline preparation and the granularity at which the arithmetic can change. |
| [I/O complexity](papers/1981-hong-kung-pebble.md) and [Timeloop](papers/2019-parashar-timeloop.md) | Distinguish communication bounds from a specific mapping. Check storage lifetimes and service rates before translating bytes into time. |

[Related methods across topics](related.md) covers verification, reversibility,
measurement design, quantization, sampling and implementation evidence.

## Topic reviews

| Topic | Question |
|---|---|
| [01](topics/01-inference-energy.md) | Energy of compute-bound versus memory-bound inference |
| [02](topics/02-matrix-multiplier-architectures.md) | Systolic arrays and alternative matrix multipliers |
| [03](topics/03-im2col-and-convolution-mapping.md) | Efficient hardware im2col and convolution mapping |
| [04](topics/04-dynamic-activation-quantization.md) | Hardware-driven dynamic activation quantization |
| [05](topics/05-outliers-and-selective-precision.md) | Outliers and selective precision |
| [06](topics/06-range-prediction-and-tracking.md) | Range prediction and tracking |
| [07](topics/07-quantization-and-structured-sparsity.md) | Quantization and structured sparsity |
| [08](topics/08-accumulation-and-block-scaling.md) | Accumulation and block-scale arithmetic |
| [09](topics/09-adaptive-low-rank-computation.md) | Adaptive low-rank computation |
| [10](topics/10-fast-matrix-multiplication.md) | Fast matrix multiplication |
| [11](topics/11-operator-fusion-and-streaming.md) | Operator fusion and streaming inference |
| [12](topics/12-adaptive-execution-control.md) | Hardware control for adaptive execution |
| [13](topics/13-end-to-end-quality.md) | End-to-end quality under runtime approximation |
| [14](topics/14-experimental-and-hardware-evaluation.md) | Portable experiments and credible hardware evaluation |
| [15](topics/15-accelerator-memory-and-execution.md) | Modern accelerator memory hierarchies and matrix/vector execution |

## Reading the evidence

Read each card for its version, source, reading scope and limitations.
“Full-text focused reading” means that the indicated parts of the full
text were examined. Keep measurements, modeled estimates, deductions and
proposals distinct. A search alone cannot establish priority.

## Paper index

[All papers by year and linked reviews](catalogue/README.md) · [Cross-cutting methods](related.md)

- [Earlier annotations and citation keys](annotations.md) retain the complete previous index.
- [Shared bibliography](references.bib) contains citation entries where available.
- [Review files](papers/) hold one canonical card per source. Reuse it across topics.

For each new source, link its card from a relevant topic and explain the
specific assumption, result or limit it changes. Cross-cutting comparisons
can also appear in [related methods](related.md). Keep the original reading
scope visible when extending a review.
Run `python3 literature/catalogue.py` from the repository root and include the updated index.
