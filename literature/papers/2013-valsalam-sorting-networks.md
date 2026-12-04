# Using Symmetry and Evolutionary Search to Minimize Sorting Networks

- Citation key: `valsalam2013sorting`.
- Authors: Vinod K. Valsalam; Risto Miikkulainen.
- Publication: Journal of Machine Learning Research14(9),pp.303–331,2013.
- Source: [primary text](https://www.jmlr.org/papers/v14/valsalam13a.html).
- Reviewed:2026-12-04; focused scope below.

## Mechanism and comparison boundary

Focused primary reading: abstract, Sections1–2 and Table1 of the publisher PDF. SENSO combines symmetry-guided construction and evolutionary optimization of comparator distributions. The background contrasts Batcher constructions with smaller special-case networks; its historical16-input comparison lists63 versus60 comparators.

Use this as a warning against treating a simple generated sorter as an optimal hardware control. Node minimization, stage depth, stable tags, key width, routing and register cost are different objectives. The paper does not price activation-observation or quantization quality on our datapath. The quoted comparison is the2013 paper's historical result, not a verified statement of the best network or proven lower bound in2026. A learned offline circuit search is also different from a runtime data-dependent activation policy. No need to invent a new sorter before establishing that ordering materially improves the inference tradeoff.
