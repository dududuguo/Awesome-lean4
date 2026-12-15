<!-- Generated from topics.json and data/*.json with python code/awesome.py --readme -->
<a name="overview"></a>

# Libraries and problem sets · 综合数学库与题集

[All subjects](../README.md) · [中文目录](../README_zh.md) · [By team](teams.md) · [使用说明 / Guide](usage.md)

[Submit a project / 提交项目](../CONTRIBUTING.md) · [data/collections.json](../data/collections.json)

- [General libraries · 综合数学库](#libraries) (4)
- [Research papers and collections · 论文与研究成果集](#papers) (6)
- [Erdős problems · 埃尔德什问题](#erdos) (20)
- [IMO and Putnam · 数学竞赛与奥赛](#competitions) (8)
- [Conjectures and benchmarks · 猜想与基准题集](#benchmarks) (4)

<a name="libraries"></a>

## General libraries · 综合数学库

- [Lean Frontier · machine-generated mathematics](https://github.com/carlok/LeanFrontier/tree/27c683977de6e4243783f8d52923d62315d4a7ed) · `carlok/LeanFrontier` · [Lean 4.36.0](https://github.com/carlok/LeanFrontier/blob/27c683977de6e4243783f8d52923d62315d4a7ed/lean-toolchain)
- [Lean Pool · projects beyond Mathlib](https://github.com/LeanPool/lean-pool/tree/0b71bbebe2f63525ffc62a1767bc250ce9b9d591) · `LeanPool/lean-pool` · [Lean 4.36.0](https://github.com/LeanPool/lean-pool/blob/0b71bbebe2f63525ffc62a1767bc250ce9b9d591/lean-toolchain)
- [Mathlib · community mathematics library](https://github.com/leanprover-community/mathlib4/tree/2ed5baebfc9de2acc4ce70a4ec174b5f15dda31f) · `leanprover-community/mathlib4` · [Lean 4.37.0-rc2](https://github.com/leanprover-community/mathlib4/blob/2ed5baebfc9de2acc4ce70a4ec174b5f15dda31f/lean-toolchain)
- [Tau Ceti · Mathlib extensions](https://github.com/TauCetiProject/TauCeti/tree/fe8ca5bb841a6c8c447853f23f8e96cff7edc983) · `TauCetiProject/TauCeti` · [Lean 4.36.0-rc1](https://github.com/TauCetiProject/TauCeti/blob/fe8ca5bb841a6c8c447853f23f8e96cff7edc983/lean-toolchain)

[↑ Top](#overview)

<a name="papers"></a>

## Research papers and collections · 论文与研究成果集

- [AlphaProof Nexus · research and competition outputs](https://github.com/google-deepmind/alphaproof-nexus-results/tree/0647711a71183c1ea492ad60860776617ce1ea88/APNOutputs) · `google-deepmind/alphaproof-nexus-results` · [Lean 4.27.0](https://github.com/google-deepmind/alphaproof-nexus-results/blob/0647711a71183c1ea492ad60860776617ce1ea88/lean-toolchain)
- [Alternative proofs of elementary results](https://github.com/alok/ConvolutedProofs/tree/44733fbcdc57d0c10b40e103e92517911c27d252) · `alok/ConvolutedProofs` · [Lean 4.22.0-rc4](https://github.com/alok/ConvolutedProofs/blob/44733fbcdc57d0c10b40e103e92517911c27d252/lean-toolchain)
- [Formal Papers · PaperLib shared library, some results use additional axioms](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib) · `google-deepmind/formal-papers` · [Lean 4.36.0](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/lean-toolchain)
- [OpenAI mathematics · selected papers in Lean](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI) · `openai/math` · [Lean 4.34.1](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/lean-toolchain)
  - [Symmetric Mahler inequality](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/Analysis/Mahler/MainTheorem.lean#L12) · [Bounded treewidth and L¹ embeddings](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/Combinatorics/TreewidthL1/Main.lean#L135) · [Removing empty bags in tree decompositions](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/Combinatorics/TreewidthL1/Main.lean#L11) ([Use / 用法](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/Combinatorics/TreewidthL1/Main.lean#L153)) · [Beal’s conjecture from four exponent families](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Signatures.lean#L56) ([Use / 用法](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Main.lean#L40)) · [Beal’s conjecture via a common prime divisor](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Main.lean#L31) ([Use / 用法](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/GCD.lean#L40)) · [Beal’s conjecture in gcd form](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/GCD.lean#L38) ([Use / 用法](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/FermatLastTheorem.lean#L36)) · [Fermat’s last theorem from Beal’s conjecture](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/FermatLastTheorem.lean#L32)
- [Proofs from THE BOOK](https://github.com/mo271/FormalBook/tree/7df264a4d5e57f9036acdf85f7a2702b3ad82a06) · `mo271/FormalBook` · [Lean 4.35.0-rc3](https://github.com/mo271/FormalBook/blob/7df264a4d5e57f9036acdf85f7a2702b3ad82a06/lean-toolchain)
- [Minimum degree Erdős–Ko–Rado theorem · arXiv 2407.14091](https://github.com/google-deepmind/formal-papers-2024/tree/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091) · `google-deepmind/formal-papers-2024` · [Lean 4.36.0](https://github.com/google-deepmind/formal-papers-2024/blob/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091/lean-toolchain)
  - [Minimum degree of intersecting families](https://github.com/google-deepmind/formal-papers-2024/blob/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091/Papers/arxiv_2407_14091/MainTheorem.lean#L782) ([Use / 用法](https://github.com/google-deepmind/formal-papers-2024/blob/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091/Papers/arxiv_2407_14091/MainTheorem.lean#L836)) · [Alternating binomial identity](https://github.com/google-deepmind/formal-papers-2024/blob/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091/Papers/arxiv_2407_14091/SpectralInequalities.lean#L381) ([Use / 用法](https://github.com/google-deepmind/formal-papers-2024/blob/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091/Papers/arxiv_2407_14091/SpectralInequalities.lean#L477))

[↑ Top](#overview)

<a name="erdos"></a>

## Erdős problems · 埃尔德什问题

- [Erdős problem collection](https://github.com/AxiomMath/erdos-public/tree/3ccf48c78b9df4aa26e1b2f90058bdd3f61da1ab) · `AxiomMath/erdos-public` · [Lean 4.27.0](https://github.com/AxiomMath/erdos-public/blob/3ccf48c78b9df4aa26e1b2f90058bdd3f61da1ab/lean-toolchain)
  - [Erdős 209 · counterexample](https://github.com/AxiomMath/erdos-public/blob/3ccf48c78b9df4aa26e1b2f90058bdd3f61da1ab/Erdos/Erdos209/solution.lean#L1191)
- [Erdős unit distances · Alpöge’s work on the uniform-constant conjecture](https://github.com/kim-em/erdos-unit-distance/tree/d748fd08b40a72f61e982325f2f0599228ca08b3) · `kim-em/erdos-unit-distance` · [Lean 4.32.2](https://github.com/kim-em/erdos-unit-distance/blob/d748fd08b40a72f61e982325f2f0599228ca08b3/lean-toolchain)
- [Erdős 111 · finite subgraphs and chromatic number](https://github.com/plasma-ai/erdos-111/tree/a65c9f85709061da48af73dd3d4d1ed93c79d2aa) · `plasma-ai/erdos-111` · [Lean 4.35.0-rc3](https://github.com/plasma-ai/erdos-111/blob/a65c9f85709061da48af73dd3d4d1ed93c79d2aa/lean-toolchain)
  - [Chromatic number](https://github.com/plasma-ai/erdos-111/blob/a65c9f85709061da48af73dd3d4d1ed93c79d2aa/Solution.lean#L36)
- [Erdős 122 · density and expanding intervals](https://github.com/plasma-ai/erdos-122/tree/547ec707ee8cf5ae2b25e65a25f21d037f961cba) · `plasma-ai/erdos-122` · [Lean 4.36.0](https://github.com/plasma-ai/erdos-122/blob/547ec707ee8cf5ae2b25e65a25f21d037f961cba/lean-toolchain)
  - [Totient function](https://github.com/plasma-ai/erdos-122/blob/547ec707ee8cf5ae2b25e65a25f21d037f961cba/Solution.lean#L51)
- [Erdős 173 · monochromatic triangles in plane two-colorings](https://github.com/plasma-ai/erdos-173/tree/aecd9f4346a62acacbef0f430cadd86055866207) · `plasma-ai/erdos-173` · [Lean 4.35.0](https://github.com/plasma-ai/erdos-173/blob/aecd9f4346a62acacbef0f430cadd86055866207/lean-toolchain)
  - [Monochromatic copies](https://github.com/plasma-ai/erdos-173/blob/aecd9f4346a62acacbef0f430cadd86055866207/Solution.lean#L26) · [Right triangle case](https://github.com/plasma-ai/erdos-173/blob/aecd9f4346a62acacbef0f430cadd86055866207/Solution.lean#L35)
- [Erdős 188 · planar coloring bounds 8 ≤ K* ≤ 42](https://github.com/plasma-ai/erdos-188/tree/0d6baed8b22fe454d9d2291ac096647baf476669) · `plasma-ai/erdos-188` · [Lean 4.35.0-rc4](https://github.com/plasma-ai/erdos-188/blob/0d6baed8b22fe454d9d2291ac096647baf476669/lean-toolchain)
  - [Upper bound 42](https://github.com/plasma-ai/erdos-188/blob/0d6baed8b22fe454d9d2291ac096647baf476669/Solution.lean#L19) · [Lower bound 8](https://github.com/plasma-ai/erdos-188/blob/0d6baed8b22fe454d9d2291ac096647baf476669/Solution.lean#L14)
- [Erdős 406 · 3-adic density bounds](https://github.com/aimer-qz/erdos-406-lean4-certified/tree/d3231dbb58809b20b56045071205d24eb23cdcd0) · `aimer-qz/erdos-406-lean4-certified` · [Lean 4.36.0](https://github.com/aimer-qz/erdos-406-lean4-certified/blob/d3231dbb58809b20b56045071205d24eb23cdcd0/lean-toolchain)
- [Erdős 408 · iterated totient heights](https://github.com/plasma-ai/erdos-408/tree/8ff35f2226e581306b082f30f383afe92e04b4a2) · `plasma-ai/erdos-408` · [Lean 4.35.0-rc3](https://github.com/plasma-ai/erdos-408/blob/8ff35f2226e581306b082f30f383afe92e04b4a2/lean-toolchain)
  - [Normal order](https://github.com/plasma-ai/erdos-408/blob/8ff35f2226e581306b082f30f383afe92e04b4a2/Solution.lean#L33)
- [Erdős 420 · partial results on shifted factorials](https://github.com/plasma-ai/erdos-420/tree/4d5c933913a044528b77d2b6388c67c46059a1a5) · `plasma-ai/erdos-420` · [Lean 4.35.0-rc4](https://github.com/plasma-ai/erdos-420/blob/4d5c933913a044528b77d2b6388c67c46059a1a5/lean-toolchain)
  - [Part III](https://github.com/plasma-ai/erdos-420/blob/4d5c933913a044528b77d2b6388c67c46059a1a5/Solution.lean#L16)
- [Erdős 535 · equal pairwise gcds](https://github.com/plasma-ai/erdos-535/tree/f71f5b894d008b4ddafe13754b350b7fb3417692) · `plasma-ai/erdos-535` · [Lean 4.35.0](https://github.com/plasma-ai/erdos-535/blob/f71f5b894d008b4ddafe13754b350b7fb3417692/lean-toolchain)
  - [GCD bound](https://github.com/plasma-ai/erdos-535/blob/f71f5b894d008b4ddafe13754b350b7fb3417692/Solution.lean#L37)
- [Erdős 548 · Erdős–Sós conjecture](https://github.com/tadamcz/erdos548/tree/c02708a6956d7b953c2e889c8bc24a0c97796313) · `tadamcz/erdos548` · [Lean 4.28.0](https://github.com/tadamcz/erdos548/blob/c02708a6956d7b953c2e889c8bc24a0c97796313/lean-toolchain)
- [Erdős 809 · rainbow odd cycles](https://github.com/plasma-ai/erdos-809/tree/bc0cc9f49a8e251f7468f0304c051832e635e791) · `plasma-ai/erdos-809` · [Lean 4.35.0-rc3](https://github.com/plasma-ai/erdos-809/blob/bc0cc9f49a8e251f7468f0304c051832e635e791/lean-toolchain)
  - [Rainbow cycles](https://github.com/plasma-ai/erdos-809/blob/bc0cc9f49a8e251f7468f0304c051832e635e791/Solution.lean#L16)
- [Erdős 870 · additive bases without minimal subbases](https://github.com/davidturturean/erdos-870/tree/a732dee4fbbef41e8a300aef264a3bc1bf505862) · `davidturturean/erdos-870` · [Lean 4.30.0-rc2](https://github.com/davidturturean/erdos-870/blob/a732dee4fbbef41e8a300aef264a3bc1bf505862/lean-toolchain)
- [Erdős 940 · partial results on powerful numbers](https://github.com/plasma-ai/erdos-940/tree/6d128b549419a310068082badb5079e85a8ec8c7) · `plasma-ai/erdos-940` · [Lean 4.35.0-rc4](https://github.com/plasma-ai/erdos-940/blob/6d128b549419a310068082badb5079e85a8ec8c7/lean-toolchain)
  - [Cubic case](https://github.com/plasma-ai/erdos-940/blob/6d128b549419a310068082badb5079e85a8ec8c7/Solution.lean#L16)
- [Erdős 1017 · clique partitions](https://github.com/plasma-ai/erdos-1017/tree/cf0e7c8e9f8da1a295e0e98ed819802abb80ad48) · `plasma-ai/erdos-1017` · [Lean 4.35.0-rc4](https://github.com/plasma-ai/erdos-1017/blob/cf0e7c8e9f8da1a295e0e98ed819802abb80ad48/lean-toolchain)
  - [Uniform asymptotic](https://github.com/plasma-ai/erdos-1017/blob/cf0e7c8e9f8da1a295e0e98ed819802abb80ad48/Solution.lean#L18)
- [Erdős 1131 · Lagrange basis integral bounds](https://github.com/plasma-ai/erdos-1131/tree/e660f09a8b62de8dc487ff6cce47ed8307e5be7d) · `plasma-ai/erdos-1131` · [Lean 4.35.0-rc4](https://github.com/plasma-ai/erdos-1131/blob/e660f09a8b62de8dc487ff6cce47ed8307e5be7d/lean-toolchain)
  - [Explicit lower bound](https://github.com/plasma-ai/erdos-1131/blob/e660f09a8b62de8dc487ff6cce47ed8307e5be7d/Solution.lean#L44)
- [Erdős 1132 · nested interpolation nodes](https://github.com/plasma-ai/erdos-1132/tree/5ab6fdac69a709deee04cbd3b562ef35f73e847e) · `plasma-ai/erdos-1132` · [Lean 4.35.0](https://github.com/plasma-ai/erdos-1132/blob/5ab6fdac69a709deee04cbd3b562ef35f73e847e/lean-toolchain)
  - [Unbounded excess](https://github.com/plasma-ai/erdos-1132/blob/5ab6fdac69a709deee04cbd3b562ef35f73e847e/Solution.lean#L20)
- [Erdős 1162 · counting subgroups of symmetric groups](https://github.com/plasma-ai/erdos-1162/tree/3b317e2b53f2756ac7e71c7362c9539701a3433a) · `plasma-ai/erdos-1162` · [Lean 4.35.0](https://github.com/plasma-ai/erdos-1162/blob/3b317e2b53f2756ac7e71c7362c9539701a3433a/lean-toolchain)
  - [Gaussian law](https://github.com/plasma-ai/erdos-1162/blob/3b317e2b53f2756ac7e71c7362c9539701a3433a/Solution.lean#L27)
- [Erdős 1163 · distribution of subgroup orders](https://github.com/plasma-ai/erdos-1163/tree/cc43b3d42b4a810fa753dc41c6f83b803ee8758b) · `plasma-ai/erdos-1163` · [Lean 4.35.0](https://github.com/plasma-ai/erdos-1163/blob/cc43b3d42b4a810fa753dc41c6f83b803ee8758b/lean-toolchain)
  - [Prime factors](https://github.com/plasma-ai/erdos-1163/blob/cc43b3d42b4a810fa753dc41c6f83b803ee8758b/Solution.lean#L30)
- [Erdős 1196 · primitive sets above a threshold](https://github.com/math-inc/Erdos1196/tree/02fba13be7487cc51315f68d8fa7ef277633d3c8) · `math-inc/Erdos1196` · [Lean 4.30.0-rc1](https://github.com/math-inc/Erdos1196/blob/02fba13be7487cc51315f68d8fa7ef277633d3c8/lean-toolchain)
  - [Primitive sets above x](https://github.com/math-inc/Erdos1196/blob/02fba13be7487cc51315f68d8fa7ef277633d3c8/PrimitiveSetsAboveX/Main.lean#L53)

[↑ Top](#overview)

<a name="competitions"></a>

## IMO and Putnam · 数学竞赛与奥赛

- [Competition problem archive](https://github.com/dwrensha/compfiles/tree/b5dd7bc532de9f0bfbf64f003a9f49f52ad6b170) · `dwrensha/compfiles` · [Lean 4.37.0-rc2](https://github.com/dwrensha/compfiles/blob/b5dd7bc532de9f0bfbf64f003a9f49f52ad6b170/lean-toolchain)
- [IMO 2026](https://github.com/AxiomMath/IMO2026/tree/c5a6a089d06d3619afe7ff45c5ccab9e2a30d5d2) · `AxiomMath/IMO2026` · [Lean 4.31.0](https://github.com/AxiomMath/IMO2026/blob/c5a6a089d06d3619afe7ff45c5ccab9e2a30d5d2/lean-toolchain)
- [IMO shortlist problems](https://github.com/mortarsanjaya/IMOSLLean4/tree/883b0326e585ac9a2148e5d67a4c335bb4f798be) · `mortarsanjaya/IMOSLLean4` · [Lean 4.35.0](https://github.com/mortarsanjaya/IMOSLLean4/blob/883b0326e585ac9a2148e5d67a4c335bb4f798be/lean-toolchain)
- [International Mathematical Olympiad problems](https://github.com/1a776/IMO-/tree/5bd21e622cca564602dde5d21bb4514ebcdd17aa) · `1a776/IMO-` · [Lean 4.24.0-rc1](https://github.com/1a776/IMO-/blob/5bd21e622cca564602dde5d21bb4514ebcdd17aa/lean-toolchain)
- [Putnam 2025](https://github.com/AxiomMath/Putnam2025/tree/2653cded72f5112acdc935b4f674711a780af95d) · `AxiomMath/Putnam2025` · [Lean 4.21.0](https://github.com/AxiomMath/Putnam2025/blob/2653cded72f5112acdc935b4f674711a780af95d/lean-toolchain)
- [Putnam 2025 solutions](https://github.com/project-numina/Numina-Putnam2025/tree/60d33c8ba19af905bd731e938ebde1c5b8c76519) · `project-numina/Numina-Putnam2025` · [Lean 4.26.0](https://github.com/project-numina/Numina-Putnam2025/blob/60d33c8ba19af905bd731e938ebde1c5b8c76519/lean-toolchain)
- [AlphaProof Nexus · research and competition outputs](https://github.com/google-deepmind/alphaproof-nexus-results/tree/0647711a71183c1ea492ad60860776617ce1ea88/APNOutputs) · `google-deepmind/alphaproof-nexus-results` · [Lean 4.27.0](https://github.com/google-deepmind/alphaproof-nexus-results/blob/0647711a71183c1ea492ad60860776617ce1ea88/lean-toolchain)
- [FormalQualBench · qualifying exam problems](https://github.com/math-inc/FormalQualBench/tree/efaa113c6a00a79e92842ce541b407d7695d7699) · `math-inc/FormalQualBench` · [Lean 4.28.0](https://github.com/math-inc/FormalQualBench/blob/efaa113c6a00a79e92842ce541b407d7695d7699/lean-toolchain)

[↑ Top](#overview)

<a name="benchmarks"></a>

## Conjectures and benchmarks · 猜想与基准题集

- [Formal Conjectures · statement collection, not a proof index](https://github.com/google-deepmind/formal-conjectures/tree/91804c04e56b45f7b1a8c398737b9df77a3118d8) · `google-deepmind/formal-conjectures` · [Lean 4.34.1](https://github.com/google-deepmind/formal-conjectures/blob/91804c04e56b45f7b1a8c398737b9df77a3118d8/lean-toolchain)
- [FormalQualBench · qualifying exam problems](https://github.com/math-inc/FormalQualBench/tree/efaa113c6a00a79e92842ce541b407d7695d7699) · `math-inc/FormalQualBench` · [Lean 4.28.0](https://github.com/math-inc/FormalQualBench/blob/efaa113c6a00a79e92842ce541b407d7695d7699/lean-toolchain)
- [Lean Triathlon · benchmarks](https://github.com/project-numina/LeanTriathlon/tree/2aede4209c203ae9901eff870744e4b77dc6173f) · `project-numina/LeanTriathlon` · [Lean 4.30.0-rc2](https://github.com/project-numina/LeanTriathlon/blob/2aede4209c203ae9901eff870744e4b77dc6173f/lean-toolchain)
- [Euclidean geometry benchmark · Numina copy](https://github.com/project-numina/LeanEuclid/tree/95fb0053b671806d236c783aa1da7432eeacf1b2) · `project-numina/LeanEuclid` · [Lean 4.8.0-rc2](https://github.com/project-numina/LeanEuclid/blob/95fb0053b671806d236c783aa1da7432eeacf1b2/lean-toolchain)

[↑ Top](#overview)
