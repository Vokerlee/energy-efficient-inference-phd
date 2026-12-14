# C-Pack: A High-Performance Microprocessor Cache Compression Algorithm

- Citation key: `chen2010cpack`.
- Authors: Xi Chen; Lei Yang; Robert P. Dick; Li Shang; Haris Lekatsas.
- IEEE TVLSI 18(8),1196–1208,2010;
  [DOI10.1109/TVLSI.2009.2020989](https://doi.org/10.1109/TVLSI.2009.2020989).
- [Author manuscript](https://ziyang.eecs.umich.edu/publications/chen10aug.pdf).
- Reviewed 14 December2026: manuscript abstract, Introduction and SectionIV.A–B;
  IV.C effective-capacity discussion. Issue metadata checked through Crossref.
  Later implementation and performance comparisons unreproduced.

## Established mechanism and comparison boundary

Combines word patterns with a dynamically updated partial-match dictionary.
Parallel dictionary processing and compressed-line placement are explicit
hardware design concerns. The paper distinguishes raw compressed size from
effective cache capacity and charges decompression overhead.

This motivates strong exact-source and layout controls before claiming an
advantage for approximate tensor storage. A sorted BF16 palette or common-prefix
reference is not C-Pack: their formats and access contracts differ. Neither
the paper's hardware estimates nor our logical byte counts establish another
accelerator's throughput, energy or task accuracy. Native executability and
future numerical queries remain separate obligations.
