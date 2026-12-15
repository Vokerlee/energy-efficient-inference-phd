# Some Guidelines and Guarantees for Common Random Numbers

- Citation key: `glasserman1992crn`.
- Paul Glasserman, David D. Yao. Management Science 38(6), 884–908, 1992.
- [Primary text](https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf),
  [publisher metadata](https://pubsonline.informs.org/doi/10.1287/mnsc.38.6.884).
- Focused reading, 15 December 2026: Introduction, printed pages 884–885,
  covariance, marginal-law and synchronization discussion. Later theorems unaudited.

## Existing apparatus and transfer boundary

Simulation comparisons can reduce variance by introducing positive covariance
while preserving individual laws. The inspected discussion makes effectiveness
depend on the compared performance functions and synchronization.

Shared randomness and comparison-directed simulation are established methods.
A numerical application must specify its observable, coupling and legitimate
randomness. Reusing seeds alone proves neither valid marginals nor useful
variance, and deterministic rounding is not stochastic by declaration.
No experiment or target-energy saving was reproduced.
