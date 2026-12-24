# On the computational complexity of (maximum) class scheduling

- Citation key: `kolen1991classes`.
- Antoon W. J. Kolen and Leo G. Kroon. European Journal of Operational Research 54 (1991), 23–38. [Full text](https://repub.eur.nl/pub/6681/eur_kroon_19.pdf).
- Reading scope: the class scheduling definition, eligibility matrices in Section 2 and Theorem 10 in Section 5.2. The reduction is not reproduced here.

## Which hardware question is already covered?

A value that must stay on the same slot from birth through its last read is a fixed interval job. Two dedicated classes of slots and one class usable by either role have exactly the eligibility matrix L3. Feasibility at given class sizes is NP-complete for general intervals. A flexible class shared by two demands therefore needs more than independent peak tests.

The [lifetime derivation](../../notes/core/which-live-values-force-a-bank-change.tex) uses the extra condition that every slot is occupied. It prices moves and role changes separately and recovers actual assignments. The general hardness result cannot be applied directly to that restriction.
