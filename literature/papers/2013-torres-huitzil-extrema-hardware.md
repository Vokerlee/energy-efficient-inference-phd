# Resource Efficient Hardware Architecture for Fast Computation of Running Max/Min Filters

- Citation key: `torreshuitzil2013extrema`.
- Cesar Torres-Huitzil. The Scientific World Journal, Article 108103 (2013),
  10 pages; DOI `10.1155/2013/108103`.
- [Publisher full text](https://onlinelibrary.wiley.com/doi/10.1155/2013/108103).
- Reviewed 14 December 2026: Sections 2–3.3 explanatory text. Displayed equations
  were missing from the extracted text; figures, RTL, synthesis and experiments
  were not independently audited. PMC access failed; publisher text was available.

## Mechanism and transfer boundary

The architecture pipelines forward aggregation, reversed-block aggregation
and merging for HGW running filters. Mirrored storage and stage delays support
continuous output after startup. Its memory mapping exploits FPGA distributed
RAM with synchronous writes and asynchronous reads.

Thus pipelined window extrema and avoiding repeated window reductions already
have hardware implementations. This provides a concrete comparator for
quantization observers. Its startup, retained intermediates and memory semantics
must be preserved; asynchronous-read behavior cannot be assigned freely to a
synchronous SRAM. Comparator count alone does not establish a feasible matrix
feeder schedule. No new quantization guarantee or target-accelerator speed is
inferred from this reading.
