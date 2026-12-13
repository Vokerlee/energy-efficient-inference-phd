# Mergeable summaries

- Citation key: `agarwal2013mergeable`.
- Authors: Pankaj K. Agarwal; Graham Cormode; Zengfeng Huang; Jeff M. Phillips; Zhewei Wei; Ke Yi.
- Publication: ACM Transactions on Database Systems 38(4), Article 26, 2013; DOI `10.1145/2500128`.
- Sources: [author publication record](https://www.cs.ox.ac.uk/people/graham.cormode/pubs/html/AgarwalCormodeHuangPhillipsWeiYi13.html), [author manuscript](https://www.cs.ox.ac.uk/people/graham.cormode/pubs/papers/mergeabletods.pdf).
- Reviewed: 2026-12-13; manuscript abstract, Introduction and Section 1.1 definitions. Manuscript has placeholder publication metadata; journal metadata follows the author record.
- Main algorithms, proofs and experiments not audited or reproduced.

## Established apparatus

Mergeability preserves a summary's size and error guarantees while combining
separate datasets. Section 1.1 distinguishes this requirement from incremental
streaming and states its storage/comparison models. Simple linear and maximum
summaries are existing cases.

## Research boundary

Generic mergeability is not a new inference contribution. A numerical observer
must additionally specify its query family, source lifetime, arithmetic and
acquisition costs. These inspected definitions do not establish a dyadic
quantization-error profile or its practical matrix-feeder value.
