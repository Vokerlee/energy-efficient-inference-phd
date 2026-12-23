# Ideas and their relationships

[Argument](README.md) · [Current decision](PLAN.md)

The identifiers preserve the development of the questions. A proposal
remains a hypothesis until its assumptions and evidence establish a result.

**Three lines of thought.** A01, A02, A06 and A07 define the inverse
design question. A03–A05 and A08 identify mechanisms and counterexamples.
A09 and A10 govern how new evidence revises the first two groups.

| Idea | Relationship | What would discriminate it |
|---|---|---|
| A01 · Specialize for a family | Repeated graph structure may change the best device under local storage and latency limits. Image and video generation are initial applications. | Which constraints disappear when the supported family narrows? |
| A02 · General principle first | A01 requires a transferable mathematical conclusion. | Predict an unseen case or show why a proposed rule fails. |
| A03 · Mixed graphs | Matrix operations feed vector functions, branches and shared readers. Their interactions determine which errors matter. | [Equal local errors](../../notes/supporting/activation-error-direction.tex) can produce different receiver errors. |
| A04 · Online adaptation | A03 determines which activation statistics must arrive before a choice. | Charge observation and fallback. Test both numerical error and whether the controller chooses a different route. |
| A05 · Two convolution paths | im2col and Winograd exemplify A01. A model-known choice, a software hint and a data-dependent switch have different costs. | Compare transforms, bank access, reuse, output service and precision at the same output. |
| A06 · Limits of specialization | Ask which combinations of concessions to generality remain legal. | Can a common execution realize two savings that were feasible separately? |
| A07 · Inverse design | Reuse the execution problem inside A06. A device supports every graph if each known graph has a feasible program. | [Quantifier order](METHODS.md) changes if one controller must commit before it knows the graph. |
| A08 · Reuse earlier work | Activation quantization, sparsity, caching and alternative multipliers remain candidate mechanisms. | A faster multiplier may expose a feeding bottleneck. A smaller representation may keep an exact fallback alive. |
| A09 · Spiral | An implementation can expose a false assumption in the general model. | [Return to the claim](RESEARCH.md) before extending a sweep. |
| A10 · Reflection | Reassess the original questions with the new numbers and changed assumptions. | Which answer changed, which objection now matters and what would justify a return? |
| A11 · Scope | Narrow the graph class when it enables a useful guarantee. | What substantive decision becomes possible? |
| A12 · Graph information | Direct matrix-to-vector transfer illustrates a choice of connections based on dependencies. | What can the compiler realize on the existing paths? |
| A13 · Price of generality | Relate A01 and A06 through the cost of incompatible hardware requirements. | How much does joint support add beyond the hardest graph? |
| A14 · Demonstration | Derive one original architecture with hardware quantization for an application class. A second domain can test transfer. | Which design choices change under different graph constraints? |
| A15 · Design depth | Specify the data path and conditions that determine feasibility. | Which implementation detail can reverse the decision? |
| A16 · Applied result | Anchor the defense in a bounded problem with a working solution and a comparison at matched quality and resources. | Where does the proposed solution win, tie or lose on a real workload? |

The design space also includes alternative arithmetic, memory layouts and
instruction support. No specific circuit, multiplication technology or hybrid
path is assumed necessary. Capacity and cycles are separate objectives.
Energy and end-to-end quality require their own measurements.

## Questions about specialization

1. What does supporting a broader family cost at equal quality and deadlines?
2. Which capabilities are sufficient, and which minimal designs are incomparable?
3. Which properties of a graph family justify a simpler architecture before full mapping?
4. Which resources can substitute for each other through numerical or program transformations, and in what increments?
5. When would the largest remaining benefit fail to justify a further loss of coverage?

The [working concept and application scope](derivations/price-of-generality.md)
links these questions to the [core note](../../notes/core/price-of-generality.pdf).
A dissertation can answer a defensible subset for a defined graph class.
