# A Framework for Adversarially Robust Streaming Algorithms

- Citation key: `beneliezer2020robuststreaming`.
- Authors: Omri Ben-Eliezer; Rajesh Jayaram; David P. Woodruff; Eylon Yogev.
- Version read: arXiv2003.14265v3, 4 November2021; initial preprint2020.
- Sources: [record](https://arxiv.org/abs/2003.14265v3), [primary PDF](https://arxiv.org/pdf/2003.14265v3).
- Reviewed: 2026-12-12; focused Introduction and Sections3.1–3.3, especially Lemma3.6 and its proof. Other proofs and experiments unreproduced.

## Mechanism and relevance

Two distinct transformations make suitable fixed-stream estimators robust to
feedback: sketch switching and counting possible computation paths. The latter
uses one estimator at a smaller failure probability and rounds released outputs.
Each fixed output transcript determines a fixed stream after fixing the
adversary's randomness. A union bound over the bounded transcript family then
handles feedback; bounded flip number and finite output precision control its size.

This is direct prior for reusing a prepared numerical observer while exposing
limited precision decisions. Generic bounded-feedback/transcript counting is
therefore established, rather than a new route around adaptive-sketch limits.

## Transfer limits

A tensor selector needs its own finite state/transcript family, fixed-input
error law and native arithmetic allowances. A small number of observed mode
changes does not prove a bound for every allowed execution. Stored sign-bank
reuse, preparation traffic, forced refresh/fallback and hidden information in
outputs must all be explicit. The streaming theorem alone supplies neither an
inference energy advantage nor a neural-network quality guarantee.
