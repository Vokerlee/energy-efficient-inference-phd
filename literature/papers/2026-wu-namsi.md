# Network-Guided Automated Synthesis of MAC Units for Neural Network Inference

- Citation key: `wu2026namsi`.
- Authors: Wu, Zhouyang; Pan, Hongyang; Wang, Chuyu; Zhuang, Ji; Zhu, Keren; Zhao, Xin; Zeng, Xuan.
- Source: [primary text](https://arxiv.org/html/2611.31986v1).
- Reviewed: 2026-12-10. **Focused primary reading**: Sections II-B and III-A–III-E; version 1, 24 November 2026. No synthesis or network reproduction.

## Mechanism and comparison boundary

NAMSI profiles calibration distributions and the operator graph, predicts
coupled network accuracy and synthesized MAC cost, and evaluates candidate
format assignments. Unseen format pairs trigger circuit synthesis/verification;
reversible lattice search proposes further assignments. The objective is
MAC-count-weighted circuit area–delay product.

Automatic accuracy/hardware co-search and non-monotone format costs are existing
work. Its objective does not measure complete request energy, traffic or a
runtime controller. The reviewed assignments are prepared per operator; a
current-input policy is a different object, whose observation and execution
costs still need evaluation. A framework or a new search algorithm cannot claim
novelty from hardware feedback alone.
