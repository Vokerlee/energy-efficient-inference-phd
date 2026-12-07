# MoBiQuant: Mixture-of-Bits Quantization for Token-Adaptive Any-Precision LLM

- Citation key: `wang2026mobiquant`.
- Authors: Dongwei Wang; Jinhee Kim; Seokho Han; Denis Gudovskiy; Yohei Nakata; Tomoyuki Okuno; KhayTze Peong; Kang Eun Jeon; Jong Hwan Ko; Yiran Chen; Huanrui Yang.
- Version: arXiv2602.20191v3,31 October2026; record marked NeurIPS2026 camera-ready. Earlier v1 title ends with “Elastic LLMs”; same work.
- Sources: [primary full text](https://arxiv.org/html/2602.20191v3); [author project](https://simwangarizona.github.io/MoBiQuant_Page/); [author code](https://github.com/SimWangArizona/MoBiQuant).
- Reviewed:2026-12-07. **Full-text focused reading**, Sections4.1–4.3, AppendixB andC.1–C.2. Code not inspected; results not reproduced.

## Mechanism and comparison boundary

Recursively encodes weight residual slices and learns a two-layer token router that chooses their runtime use. Main experiments keep activations16-bit. Joint calibration trains quantization/router parameters; AppendixC.2 additionally calibrates layer thresholds for a requested average precision. Live routing is real, but not a calibration-free activation-range controller.

AppendixB bounds dropped remainders; its zero-mean statement assumes approximately uniform residues. Do not infer universal unbiased errors or monotone receiving-output quality. Residual refinement and shared-scale reconstruction are established ideas; neither is new in our fixed-query carrier.

Compare actual controller arithmetic, learned preparation, packet/state retention and receiving costs. GPU packing/routing kernels do not establish throughput on our array. Exact preservation of two pre-existing activation queries, without a learned router, remains a separate implementation contract rather than a novelty conclusion.
