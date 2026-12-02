# Breaking the DSP Wall: A Software–Hardware Co-Designed, Adaptive Error-Compensated MAC Architecture for Efficient Edge AI

- Citation key: `liu2026aemac`.
- Authors: Changyan Liu; Juntai Heiyan.
- Publication: Electronics15(8),1586,2026-04-10; DOI10.3390/electronics15081586.
- Source: [publisher full text](https://www.mdpi.com/2079-9292/15/8/1586).
- Reviewed:2026-12-02. Full-text focused reading, Sections3–5: error model, algorithm1, datapath and calibration workflow. No hardware/model reproduction.

## Mechanism and comparison boundary

Hardware magnitude comparisons dispatch scaled activations among three LUT-based
arithmetic modes. Low-precision modes add a fixed accumulator correction. The
FPGA design uses comparators, truncated multiplication and carry-chain injection.

Despite dynamic terminology, Section5.1 prepares the scaling factor from100
training samples and a percentile rule. Section3.6 describes offline-calibrated
thresholds. Online mode detection is real; autonomous current-range estimation
is a separate contribution requiring another comparison.

The bias argument assumes uniformly distributed fractional errors. Our algebra
check: the stated mixture expectation is alpha minus one half, so cancellation
is exact only at alpha=one half under those assumptions. An activation-error
mean alone also does not determine a weighted convolution's output bias.
These are limits on transferring the argument, not reproduced accuracy results.

Reported FPGA energy relies on post-implementation switching simulation and
projection, rather than a whole-device energy measurement. Fixed correction,
precision dispatch and hardware/software co-design are therefore prior art;
the inspected method does not establish a calibration-free quality guarantee.
