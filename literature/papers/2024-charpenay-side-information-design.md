# Side Information Design in Zero-Error Coding for Computing

- Citation key: `charpenay2024sideinformation`.
- Nicolas Charpenay; Maël Le Treust; Aline Roumy.
- Entropy 26(4), 338, 2024; DOI: 10.3390/e26040338.
- [Published primary text](https://www.mdpi.com/1099-4300/26/4/338).
- Reviewed 12 December 2026: Introduction, Section 2, Definitions 1–3.
  Refreshed 15 December: Section 3.1/Definition 4. Main rate proofs,
  optimization algorithms and experiments remain unaudited.

## Established apparatus and comparison boundary

An encoder sees a source and a coarse function of the decoder's request;
the decoder recovers the requested function with zero error. The model trades
encoder-side-information entropy against expected prefix-code rate for finite
i.i.d. sources. The characteristic graph includes the encoder's source/context
pair, with confusability determined by a compatible decoder request.

Useful knowledge of a future consumer and context-dependent distinctions are
therefore established coding concepts. ISA hints or late numerical queries do
not create a new general principle. Fixed-width retained state, worst-case
latency, acquisition arithmetic and physical service require explicit transfer;
entropy is not directly the cost of obtaining a hint. The later rate results'
full-support or other premises must not be inferred for neural tensors.
Exact requested answers and choosing any common admissible action also have
different compatibility conditions; maximal-distortion hypergraph coding is
an additional existing comparator.
