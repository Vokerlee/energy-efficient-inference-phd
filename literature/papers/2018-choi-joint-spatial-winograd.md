# Compression of Deep Convolutional Neural Networks under Joint Sparsity Constraints

- Citation key: `choi2018jointwinograd`.
- Authors: Yoojin Choi; Mostafa El-Khamy; Jungwon Lee.
- Version: arXiv1805.08303v2,29October2018; preprint.
- Source: [primary manuscript](https://arxiv.org/pdf/1805.08303v2).
- Reviewed: 2026-12-06. **Full-text focused reading**, Figure1, Sections2.2,3 and4, equations9–11 and deployment discussion. Reported compression/accuracy results were not reproduced.

## Mechanism and relevance

The authors prepare one compressed model for either spatial-domain or Winograd-domain deployment. They explicitly describe the compatibility problem caused by learning independent transformed coefficients: there are more transformed coefficients than spatial filter parameters, so a generic modified transformed filter need not map back to the original spatial form.

Training uses joint partial regularizers, followed by spatial weight quantization, codebook fine-tuning with a Winograd regularizer, and lossless source coding. Deployment reconstructs spatial weights; the Winograd path transforms them and prunes transformed coefficients. The preparation includes optimization, and path-specific pruning is not a proof of bit-identical spatial and Winograd arithmetic.

## Comparison boundary

A universal compressed model and cross-domain consistency are established objectives. Neither is sufficient novelty for a new proposal. Compare exact represented operators, rounding and accumulator contracts, preparation data/training, final task quality and resource costs.

The focused sections do not establish live hardware selection from current activation ranges, exact constrained INT8 transformed coefficients without retraining, or a bank/timing/energy contract for this target array. Those are comparison questions, not confirmed literature gaps. Sampling weight distortion alone cannot show an advantage over the trained/pruned models in this paper.
