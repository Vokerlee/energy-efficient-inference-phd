# Deterministic Verification and Computation of Real Matrix Products Have the Same Arithmetic Exponent

- Citation key: `chen2026deterministicverification`.
- Xiangle Chen. arXiv:2611.34814v1, 25 November 2026; preprint.
- [Primary text](https://arxiv.org/html/2611.34814),
  [metadata and author contribution statement](https://arxiv.org/abs/2611.34814).
- Focused reading, 15 December 2026: Sections 2–5 model, theorem and proof
  argument; Sections 6–7 scope. Not an independent formal validation.

## Claim, status and transfer boundary

The manuscript claims an exact-real decision-tree verification lower bound
through bilinear border rank. Its numerical exponent specialization explicitly
assumes a separate preprint's lower bound, which was not validated here.
The author requests independent checking of the AI-assisted proof.

The model tests exact equality for all real matrix inputs. It does not
directly establish a lower bound for BF16/FP32 execution, a tolerance or
three-outcome certificate, fixed-weight preprocessing, or fixed native panels.
Those require separate reductions and cost models. Do not treat this preprint
as an established impossibility result for adaptive inference or as proof of
target latency/energy. The unconditional model claim and conditional numerical
specialization must remain distinct.
