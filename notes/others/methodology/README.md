# Evaluation and workload selection

[Specialized references](../README.md) · [Reading guide](../../README.md)

Use these notes when choosing the comparison or checking how much of the
end-to-end workload the proposed change can affect. The model profiles apply
to the recorded configurations.

| Note | What it explains | Files |
|---|---|---|
| A controlled search process for inference optimizations | How to select a baseline, separate arithmetic effects and decide what evidence would justify revisiting a negative result. | [PDF](optimization-search-methodology.pdf) · [LaTeX](optimization-search-methodology.tex) |
| Generative inference: workload scope and optimization relevance | How the decoder and denoiser contribute to a complete request in specific SANA and LTX configurations, and how temporal chunking and reuse affect the comparison. | [PDF](generative-workload-scope.pdf) · [LaTeX](generative-workload-scope.tex) |
