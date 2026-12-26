# GCNet: Non-local Networks Meet Squeeze-Excitation Networks and Beyond

- Citation key: `cao2019gcnet`.
- Authors: Yue Cao, Jiarui Xu, Stephen Lin, Fangyun Wei and Han Hu.
- [Paper](https://arxiv.org/abs/1904.11492). Focused reading of the abstract and query-independent motivation, 2026-12-26.

## A shared-source test

The context operator replaces separate query outputs by one global
summary. A spatial score and the value being averaged can be derived
from the same input. A cost model assigning independent data to those
two fields must justify that freedom at the producer.

For the implementation considered here the exact graph comes from
[the timm source](2026-timm-gcresnet-context.md). The specific
coefficients and numerical conventions are properties of the chosen
implementation and test.
