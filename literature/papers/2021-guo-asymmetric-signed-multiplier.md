# A Reconfigurable Multiplier for Signed Multiplications with Asymmetric Bit-Widths

- Citation key: `guo2021asymmetricmultiplier`.
- Authors: Chuliang Guo; Li Zhang; Xian Zhou; Grace Li Zhang; Bing Li; Weikang Qian; Xunzhao Yin; Cheng Zhuo.
- Publication: ACM JETC 17(4), article 48, 2021; DOI10.1145/3446213.
- Source: [author PDF](https://gc.sjtu.edu.cn/~wkqian/papers/Guo_Zhang_Zhou_Zhang_Li_Qian_Yin_Zhuo_A_Reconfigurable_Multiplier_for_Signed_Multiplications_with_Asymmetric_Bit_Widths.pdf).
- Reviewed: 2026-12-06. Status: **partial primary-text reading**: abstract, Sections 3.1 and 4; complete arithmetic proof unread.

## Relevance and limits

The design partitions signed unequal-width products into shorter exact
subproducts and combines them through an approximate merger. Reconfiguration
also supports parallel shorter products. Thus asymmetric operand widths and
sign-extension decomposition are established hardware techniques.

The reported FPGA comparison includes a Gaussian image-filter example. It
neither validates our neural-network quality nor supplies transferable energy
numbers. Most importantly, approximate merging changes arithmetic; it cannot
replace an exact native-five-bit comparator without declaring that change.

Use it to distinguish operand format, configurable multiplier and live
activation-selection contributions. It does not establish a calibration-free
current-row precision controller. Our proposed LOW4/virtual-sign decomposition
must be compared with exact asymmetric arithmetic and its data interfaces,
not credited as a novel multiplier merely because operands have unequal widths.
