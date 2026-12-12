# AquaPIC: Boosting On-device LLM Quantization via Prefetching Input-wise Compensation

- Citation key: `anonymous2026aquapic`.
- Authors: anonymous submission; identity not inferred.
- Status: ICLR2027 submission3851, indexed in2026; acceptance and manuscript revision not verified.
- Sources: [OpenReview record](https://openreview.net/forum?id=BhYm577QTB), [indexed abstract mirror](https://acceptodds.com/papers/iclr2027-3851).
- Screened: 2026-12-12. **Mirror abstract only**: primary forum/PDF/API access failed. Full algorithm and proofs unread; no reproduction.

## Screened mechanism and unresolved comparison

The abstract describes input-partition-specific low-rank compensators stored
in secondary memory, plus prediction and prefetching while an earlier block
executes. Input-aware correction selection combined with memory staging is
therefore a necessary comparison lead.

This limited reading cannot establish a certified omission rule, arithmetic
semantics, complete memory costs or matched quality/latency settings. Reviewer
summaries are not substitutes for the manuscript or independently inspected
code. Do not treat the reported abstract results as reproduced hardware gains
or infer absence of a particular controller from this screening.
