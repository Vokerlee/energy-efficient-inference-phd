# Runtime Abstract Interpretation for Numerical Accuracy and Robustness

- Citation key: `vedrine2021runtimeabstract`.
- Franck Védrine; Maxime Jacquemin; Nikolai Kosmatov; Julien Signoles.
  VMCAI 2021, LNCS 12597:243–266. DOI `10.1007/978-3-030-67067-2_12`.
- [Authors’ final manuscript](https://nikolai-kosmatov.eu/publications/vedrine_jks_vmcai_2021.pdf).
- Reviewed 15 December 2026: Introduction, Section 3, selected Section 4.1,
  Section 4.2 domain/operation discussion and Section 4.3 through placement
  Criteria 1–3 and their caveats. Full tool correctness, linked artifact,
  source code and experiments not independently reproduced.

## Existing apparatus and research boundary

FLDBox embeds abstract numerical analysis into execution, exploring unstable
branches within split–merge sections. Saved state, joins and section placement
are explicit work. Its stated implementation cannot merge differing non-floating
variables and may extend a section into callers. This is a tool/domain
restriction, not an impossibility of relationally tracking mode bits or counts.
Thin input scenarios also differ from deployment-wide guarantees. A custom
finite-versus-finite matrix comparison requires sound primitive semantics;
the paper’s real/machine domains do not automatically supply them.
