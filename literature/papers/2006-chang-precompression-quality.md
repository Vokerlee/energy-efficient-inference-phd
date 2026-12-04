# Precompression Quality-Control Algorithm for JPEG 2000

- Citation key: `chang2006precompression`.
- Authors: Yu-Wei Chang; Hung-Chi Fang; Chih-Chi Cheng; Chun-Chia Chen; Liang-Gee Chen.
- Publication: IEEE TIP 15(11), 3279–3293, November 2006. DOI `10.1109/TIP.2006.882013`.
- Sources: [author PDF](https://homepage.ntu.edu.tw/~lgchen/publication/paper/%5BJ%5D%5B2006%5D%5BTIP%5D%5BYu-Wei.Chang%5D%5B1%5D.pdf); [bibliographic record](https://pubmed.ncbi.nlm.nih.gov/17076390/).
- Reviewed: 2026-12-04. Status: **full-text focused reading**, abstract and introduction/problem setup; detailed predictor derivation not reviewed. No reproduction.

## Mechanism and relevance

The method predicts coding-pass rate and distortion and selects truncation before entropy coding. Discarded contexts then require neither coding nor temporary bitstream storage. The paper explicitly measures computational work through processed contexts and memory through buffered streams.

## Transfer limits

This is precedent for making representation decisions before expensive downstream processing. It does not show current neural activation budgets or unchanged task outputs. Prediction error, estimator work and retained buffering must be accounted for. An exact causal search hint should be distinguished from approximate early termination: only the latter changes the chosen policy and requires renewed task-quality validation.
