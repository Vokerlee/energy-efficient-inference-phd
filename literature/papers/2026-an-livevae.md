# LiveVAE: Causal Window Attention Makes Efficient Streaming Video VAE

- Citation key: `an2026livevae`.
- Authors: Jiachen An; Sijie Zhao; Le Li; Hongyu Liu; Zhiyuan Li; Tianyu Yang; Xiaoyu Kong; Xunliang Cai; Yong Zhang; Chi-Man Pun; Xiaoming Wei; Xiaodong Cun.
- Version: arXiv:2611.34912v1, submitted 2026-11-25; preprint.
- Sources: [paper](https://arxiv.org/html/2611.34912v1), [author code page](https://github.com/MeiGen-AI/LiveVAE).
- Reviewed: 2026-12-01. Status: **full-text focused reading**.
- Focus: Sections 3.2–3.4 and Table 1; code not executed.

## Mechanism

Replaces pretrained video encoders and decoders with causal local-window
attention. Independent distillation followed by joint finetuning preserves
latent compatibility. Bounded temporal KV caches support streaming. The
implementation fuses normalization/rotation and attention merging, compiles
static regions, and uses FFN FP8 QAT with a higher-precision final decoder
block. Its reported quality sensitivity is concentrated in specific blocks;
per-block evaluation and trained precision exceptions are existing practice.

## Relevance and limits

An architectural alternative to optimizing unchanged causal convolutions.
Include both encoder and decoder in application scope, and compare complete
pipelines. Its GPU latency results do not establish energy on our matrix
interface. Training and replacement-network costs distinguish this approach
from untrained runtime source-range selection. It neither validates nor
excludes a particular integer convolution feeder. Availability of a linked
repository does not establish released compatible checkpoints or reproduced
results. An implementation comparison remains outstanding.
