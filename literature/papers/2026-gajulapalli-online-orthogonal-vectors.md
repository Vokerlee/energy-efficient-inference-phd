# Online Orthogonal Vectors Revisited

- Citation key: `gajulapalli2026onlineov`.
- Authors: Karthik Gajulapalli; Alexander Golovnev; Samuel King; Sidhant Saraogi.
- Preprint,6May2026,arXiv:2605.04798v1,37PDFpages.
- [Primary version](https://arxiv.org/pdf/2605.04798v1).
- Reviewed12December2026: introduction/result statements, Sections2.1–2.3
  definitions, Section4.1 Lemma4.2/Theorem4.3 reduction and Corollary4.4
  statement. Detailed upper-bound
  algorithms, other applications and implementations were not audited.

## Why a one-bit observation may remain expensive

OnlineOV preprocesses Boolean vectors and answers whether any is orthogonal
to a supplied query. The paper gives deterministic algorithms and conditional
space/query lower bounds. Theorem4.3 assumes non-uniform SETH: unrestricted
preprocessing does not yield simultaneously fixed polynomial space and
strongly sublinear query time for its stated growing-dimensional batch class.
This is conditional, not a physical energy or fixed-size accelerator bound.
Corollary4.4 also covers monotone fixed-width DNF queries.

The newer algorithms also refute an earlier indexing conjecture. Do not use
that superseded conjecture as an established limitation.

For numerical controllers, distinguish output size from query complexity:
one Boolean answer can encode a substantial search. Exact decisions, safe
abstention, distributional success and fixed relative-margin promises are
different contracts. Translating this prior to quantization requires an
explicit reduction, arithmetic model and acquisition cost; no neural-network
performance conclusion follows directly.
