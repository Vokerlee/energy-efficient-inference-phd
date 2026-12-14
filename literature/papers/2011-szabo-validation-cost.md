# An Analysis of the Cost of Validating Semantic Composability

- Citation key: `szabo2011validationcost`.
- Claudia Szabo; Yong Meng Teo. PADS 2011, pp. 1–8.
- DOI: `10.1109/PADS.2011.5936769`.
- [Author text hosted by CADP](https://cadp.inria.fr/ftp/publications/others/Szabo-Teo-11.pdf),
  [CADP publication record](https://cadp.inria.fr/case-studies/09-c-semantic-comp.html).
- Reviewed 15 December 2026: author-text Sections 1–2 and Section 3 through
  3.1; later experiments inspected only where stated below. The hosted text
  has 16 pages and identifies the shorter PADS publication in a footnote.
  A 2012 journal record exists; its full text was not compared.

## Established baseline and limits

Validation cost already depends on both simulation structure and the chosen
validation abstraction. The authors distinguish general-property checking
from comparison with a reference, and time-aware from timeless representations.
They price validation using host computation time and discuss validation-window
length. Section 3.1 documents adapted or reimplemented comparators and an
integer mapping assumption, rather than uniformly using original artifacts.

The Section 3.4 fork/join example was inspected: increased reference-comparison
cost and capped coordination verification are reported for that construction.
Its runtimes are not neural-accelerator energy or universal scaling laws.

This is a prior for charging certificate construction and reference acquisition.
It prevents claiming that validation overhead or compositional validity is a
new general research question. A finite-arithmetic, claim-specific method still
needs its own soundness and operational comparison. No code or experiment was
reproduced; the related CADP project does not independently validate this study.
