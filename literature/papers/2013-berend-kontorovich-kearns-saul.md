# On the concentration of the missing mass

- Citation key: `berend2013missingmass`.
- Authors: Daniel Berend; Aryeh Kontorovich.
- Publication: Electronic Communications in Probability 18, article 3, 1–7 (2013); DOI 10.1214/ECP.v18-2359.
- Sources: [primary preprint](https://arxiv.org/pdf/1210.3248), [arXiv record](https://arxiv.org/abs/1210.3248), [journal metadata](https://www.maths.tcd.ie/EMIS/journals/EJP-ECP/article/view/2359.html).
- Reviewed: 2026-12-11. **Focused primary reading**: introductory equation 3, Theorem 4/equation 6 and its proof, and the scope of Lemma 5. The arXiv record is dated 2012, while the retrieved PDF displays 9 September 2018; journal metadata is separately dated 2013. No priority claim follows from the PDF display date.

## Result and numerical-law boundary

Proves the Kearns–Saul exponential-moment bound for a centered Bernoulli
variable, including the removable half-probability limit. The coefficient
depends on the Bernoulli probability; variance alone cannot replace it.
Lemma 5's sharper expression has one-sided parameter restrictions and is
not a blanket two-sided vector proxy.

For finite-probability stochastic rounding this can supply a scalar MGF
coefficient, conditional on the actual implemented probability and scale.
Combining coordinates still needs a joint MGF contract; four-wise
independence or measured near-zero means are insufficient by themselves.
Rounding bias, clipping, reuse and finite coefficients remain separate.

The original Kearns–Saul 1998 paper was not read. This paper provides a
classical probability tool, not a neural quantizer, current-input controller,
hardware implementation or final-task quality guarantee. A grouped-statistic
approximation needs its own conservative derivation and cost comparison.
