# A Block-Floating-Point-Based Realization of the Block LMS Algorithm

- Citation key: `chakraborty2006blocklms`.
- Authors: Mrityunjoy Chakraborty; Rafiahamed Shaik; Moon Ho Lee.
- IEEE Transactions on Circuits and Systems II: Express Briefs 53(9),812–816,2006.
- DOI:10.1109/TCSII.2006.880333.
- [Author-hosted primary paper](https://facweb.iitkgp.ac.in/~mchakraborty/assets/pdf/blms.pdf).
- Reviewed13December2026: introduction, SectionII and SectionIII.A–B prose,
  especially exponent assignment and delayed-data rescaling. Extracted formulas
  are incomplete and PDF screenshots were inaccessible; detailed equations,
  later implementation and performance results were not audited.

## Existing state maintenance

The paper maintains separate data and filter-coefficient BFP representations.
It describes a nondecreasing coefficient exponent and shifting delayed data
to align adjacent blocks during a transition. Updating stored mantissas as
scales change is therefore established signal-processing machinery.

This does not establish exact independent nearest-even requantization of
the original values under arbitrary overlapping consumer groups. Such a
contract needs its own retained information and update proof. A comparison
must count rescaling, delayed storage and access scheduling; neither shifting
nor maintaining a shared exponent is novel by itself. No accelerator-energy
or neural-quality result was reproduced.
