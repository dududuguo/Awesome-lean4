<!-- Generated from topics.json and data/*.json with python code/awesome.py --readme -->
<a name="overview"></a>

# Combinatorics and graphs · 组合与图论

[All subjects](../README.md) · [中文目录](../README_zh.md) · [By team](teams.md) · [使用说明 / Guide](usage.md)

[Submit a project / 提交项目](../CONTRIBUTING.md) · [data/combinatorics.json](../data/combinatorics.json)

- [Additive combinatorics · 加法组合](#additive) (13)
- [Graphs and networks · 图论与网络](#graph) (29)
- [Coloring and Ramsey theory · 染色与拉姆齐理论](#coloring) (8)
- [Extremal combinatorics · 极值组合与集合族](#extremal) (11)
- [Enumeration and generating functions · 计数组合与生成函数](#enumeration) (29)
- [Matroids and ordered sets · 拟阵与偏序集](#matroids) (4)
- [Discrete geometry · 离散几何](#discrete-geometry) (11)
- [Boolean functions · 布尔函数分析](#boolean) (4)
- [Combinatorial games and surreal numbers · 组合博弈与超实数](#games) (5)
- [Discrete structures and sequences · 离散结构与序列](#sequences) (11)

<a name="additive"></a>

## Additive combinatorics · 加法组合

- [Additive combinatorics](https://github.com/leanprover-community/add-combi/tree/e9e0a67d2cbe745761df8c95eea029a735c2b509) · `leanprover-community/add-combi` · [Lean 4.37.0-rc1](https://github.com/leanprover-community/add-combi/blob/e9e0a67d2cbe745761df8c95eea029a735c2b509/lean-toolchain)
- [Arithmetic progressions and almost periodicity](https://github.com/YaelDillies/apap/tree/7ef26d9ffddbd9a8ee7a297e23712a7792e6ce93) · `YaelDillies/apap` · [Lean 4.37.0-rc1](https://github.com/YaelDillies/apap/blob/7ef26d9ffddbd9a8ee7a297e23712a7792e6ce93/lean-toolchain)
  - [Chang’s lemma](https://github.com/YaelDillies/apap/blob/7ef26d9ffddbd9a8ee7a297e23712a7792e6ce93/APAP/Prereqs/Chang.lean#L177) · [Large spectrum energy bound](https://github.com/YaelDillies/apap/blob/7ef26d9ffddbd9a8ee7a297e23712a7792e6ce93/APAP/Prereqs/Chang.lean#L169) ([Use / 用法](https://github.com/YaelDillies/apap/blob/7ef26d9ffddbd9a8ee7a297e23712a7792e6ce93/APAP/Prereqs/Chang.lean#L193))
- [Ben Green’s problem 40 · refutation of the all-length divergence variant](https://github.com/OurGoldbachProofs/green-40-linear-covering/tree/b7359bf8059b074aecb6afc76e6852bb8e151898) · `OurGoldbachProofs/green-40-linear-covering` · [Lean 4.36.0](https://github.com/OurGoldbachProofs/green-40-linear-covering/blob/b7359bf8059b074aecb6afc76e6852bb8e151898/lean-toolchain)
- [Ben Green’s problem 56 · no prime-independent exponent in the s = 2 Gowers inverse bound](https://github.com/OurGoldbachProofs/green-56-uniform-exponent/tree/0a2f7f60dcd15eeb77e8d9bfd79bad437e113fc0) · `OurGoldbachProofs/green-56-uniform-exponent` · [Lean 4.36.0](https://github.com/OurGoldbachProofs/green-56-uniform-exponent/blob/0a2f7f60dcd15eeb77e8d9bfd79bad437e113fc0/lean-toolchain)
- [Corner-free sets and communication complexity](https://github.com/YaelDillies/chandra-furst-lipton/tree/3cead8ce96ea6bb448d24fd35e782bca8400cb0e) · `YaelDillies/chandra-furst-lipton` · [Lean 4.32.0](https://github.com/YaelDillies/chandra-furst-lipton/blob/3cead8ce96ea6bb448d24fd35e782bca8400cb0e/lean-toolchain)
- [Erdős 870 · additive bases without minimal subbases](https://github.com/davidturturean/erdos-870/tree/a732dee4fbbef41e8a300aef264a3bc1bf505862) · `davidturturean/erdos-870` · [Lean 4.30.0-rc2](https://github.com/davidturturean/erdos-870/blob/a732dee4fbbef41e8a300aef264a3bc1bf505862/lean-toolchain)
- [Furstenberg–Sárközy lower bounds](https://github.com/JD-Jones-ASES/fs-formal/tree/4e796565301b1425c53e807a6edf408535b2e922) · `JD-Jones-ASES/fs-formal` · [Lean 4.33.0](https://github.com/JD-Jones-ASES/fs-formal/blob/4e796565301b1425c53e807a6edf408535b2e922/lean-toolchain)
- [Polynomial Freiman–Ruzsa and entropy](https://github.com/teorth/pfr/tree/33488bffbe72da5f8939701e89d1ccc0d6954ce6) · `teorth/pfr` · [Lean 4.37.0-rc1](https://github.com/teorth/pfr/blob/33488bffbe72da5f8939701e89d1ccc0d6954ce6/lean-toolchain)
  - [Polynomial Freiman–Ruzsa over 𝔽₂](https://github.com/teorth/pfr/blob/33488bffbe72da5f8939701e89d1ccc0d6954ce6/PFR/Main.lean#L261) · [Entropic Ruzsa triangle inequality](https://github.com/teorth/pfr/blob/33488bffbe72da5f8939701e89d1ccc0d6954ce6/PFR/ForMathlib/Entropy/RuzsaDist.lean#L443)
- [Square-difference-free sets](https://github.com/JD-Jones-ASES/ns-lean/tree/035e9b0c147630e35631e4401433660f695d1fba) · `JD-Jones-ASES/ns-lean` · [Lean 4.33.0](https://github.com/JD-Jones-ASES/ns-lean/blob/035e9b0c147630e35631e4401433660f695d1fba/lean-toolchain)
- [The sum–product conjecture fails over the reals · conditional on Martinet towers](https://github.com/mathlib-initiative/sum_product/tree/80e4127a67742659d521466204c6d2d7e0ca2b3f) · `mathlib-initiative/sum_product` · [Lean 4.31.0-rc1](https://github.com/mathlib-initiative/sum_product/blob/80e4127a67742659d521466204c6d2d7e0ca2b3f/lean-toolchain)
- [Chen’s theorem · Goldbach 1+2](https://github.com/subfish-zhou/goldbach-lean/tree/9d4c3a4010d42aedd9e7231bf94386019cfffccc) · `subfish-zhou/goldbach-lean` · [Lean 4.33.0-rc1](https://github.com/subfish-zhou/goldbach-lean/blob/9d4c3a4010d42aedd9e7231bf94386019cfffccc/lean-toolchain)
- [Effective Mordell, recurrence sequences and sum–product bounds · Levent Alpöge et al. (mirror)](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03) · `Deicyde/alpoge-dec14` · [Lean 4.34.1](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/lean-toolchain)
  - [Erdős–Szemerédi sum–product bounds over number fields](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/ErdosSzemerediProved.lean#L20)
- [Erdős 535 · equal pairwise gcds](https://github.com/plasma-ai/erdos-535/tree/f71f5b894d008b4ddafe13754b350b7fb3417692) · `plasma-ai/erdos-535` · [Lean 4.35.0](https://github.com/plasma-ai/erdos-535/blob/f71f5b894d008b4ddafe13754b350b7fb3417692/lean-toolchain)
  - [GCD bound](https://github.com/plasma-ai/erdos-535/blob/f71f5b894d008b4ddafe13754b350b7fb3417692/Solution.lean#L37)

[↑ Top](#overview)

<a name="graph"></a>

## Graphs and networks · 图论与网络

- [Cambridge combinatorics and graph theory](https://github.com/YaelDillies/cam-combi/tree/844be46b115ffc0b8a72bec5e0423cf5397ee67a) · `YaelDillies/cam-combi` · [Lean 4.37.0-rc1](https://github.com/YaelDillies/cam-combi/blob/844be46b115ffc0b8a72bec5e0423cf5397ee67a/lean-toolchain)
- [Chip firing and Riemann–Roch for graphs](https://github.com/DhyeyMavani2003/chip-firing-with-lean/tree/5b422d855c02af60591121ba7c11b5e8242542b8) · `DhyeyMavani2003/chip-firing-with-lean` · [Lean 4.34.0-rc2](https://github.com/DhyeyMavani2003/chip-firing-with-lean/blob/5b422d855c02af60591121ba7c11b5e8242542b8/lean-toolchain)
- [Cycle double covers of finite loopless bridgeless multigraphs](https://github.com/openai/cdc-lean/tree/577e9d9ea326d520f80672ee69b830bf1d513df5) · `openai/cdc-lean` · [Lean 4.31.0](https://github.com/openai/cdc-lean/blob/577e9d9ea326d520f80672ee69b830bf1d513df5/lean-toolchain)
  - [Cycle double cover of a bridgeless graph](https://github.com/openai/cdc-lean/blob/577e9d9ea326d520f80672ee69b830bf1d513df5/CDCLean/Main.lean#L58) · [Jaeger–Kilpatrick eight-flow theorem](https://github.com/openai/cdc-lean/blob/577e9d9ea326d520f80672ee69b830bf1d513df5/CDCLean/JaegerKilpatrick.lean#L1205) ([Use / 用法](https://github.com/openai/cdc-lean/blob/577e9d9ea326d520f80672ee69b830bf1d513df5/CDCLean/Main.lean#L66))
- [Expander graphs](https://github.com/celioboulay/expander-graphs/tree/f977fcdab5ff18e20f796577c61a53add70f68f8) · `celioboulay/expander-graphs` · [Lean 4.31.0-rc1](https://github.com/celioboulay/expander-graphs/blob/f977fcdab5ff18e20f796577c61a53add70f68f8/lean-toolchain)
- [Fon-Der-Flaass bound for oriented graphs without induced directed 4-cycles](https://github.com/OurGoldbachProofs/fon-der-flaass-bound/tree/d68b087186f323d5e7e458e5e42547ffae2eaf9e) · `OurGoldbachProofs/fon-der-flaass-bound` · [Lean 4.36.0](https://github.com/OurGoldbachProofs/fon-der-flaass-bound/blob/d68b087186f323d5e7e458e5e42547ffae2eaf9e/lean-toolchain)
- [Frucht’s theorem](https://github.com/znssong/Frucht/tree/458c314dcd53131a72d4e1c048cf7853fa0bbfef) · `znssong/Frucht` · [Lean 4.29.0-rc4](https://github.com/znssong/Frucht/blob/458c314dcd53131a72d4e1c048cf7853fa0bbfef/lean-toolchain)
- [Graph theory library](https://github.com/PeterKementzey/graph-library-for-lean4/tree/913d75d381c9e0f27fb8f98117b52e15573fd1d6) · `PeterKementzey/graph-library-for-lean4` · [Lean 4.12.0](https://github.com/PeterKementzey/graph-library-for-lean4/blob/913d75d381c9e0f27fb8f98117b52e15573fd1d6/lean-toolchain)
- [Hypergraph matching polynomials and zero-free polydiscs](https://github.com/OurGoldbachProofs/hypergraph-matching-tools/tree/10785dc0ff17c0b869a70626ed48739b3192ea14) · `OurGoldbachProofs/hypergraph-matching-tools` · [Lean 4.36.0](https://github.com/OurGoldbachProofs/hypergraph-matching-tools/blob/10785dc0ff17c0b869a70626ed48739b3192ea14/lean-toolchain)
- [Infinite trees of finite degree](https://github.com/monsterkrampe/Possibly-Infinite-Trees/tree/61b52965f2f162a0f12d76bc279b32ba0c5de226) · `monsterkrampe/Possibly-Infinite-Trees` · [Lean 4.32.0](https://github.com/monsterkrampe/Possibly-Infinite-Trees/blob/61b52965f2f162a0f12d76bc279b32ba0c5de226/lean-toolchain)
- [Noncommutative graph theory](https://github.com/themathqueen/monlib4/tree/e419fa0ccd7571cae77486fdef5a395de989df22) · `themathqueen/monlib4` · [Lean 4.21.0-rc3](https://github.com/themathqueen/monlib4/blob/e419fa0ccd7571cae77486fdef5a395de989df22/lean-toolchain)
- [Oddomorphisms and split-off minors](https://github.com/karirogg/strong-roberson-conjecture-for-split-off-minors/tree/f93926d1c29164f03713bfee580bca8898d14014) · `karirogg/strong-roberson-conjecture-for-split-off-minors` · [Lean 4.32.1](https://github.com/karirogg/strong-roberson-conjecture-for-split-off-minors/blob/f93926d1c29164f03713bfee580bca8898d14014/lean-toolchain)
- [3SUM, all-pairs shortest paths and min-plus products](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b/3sum-apsp) · `anthropics/formal-math` · [Lean 4.33.1](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/3sum-apsp/lean-toolchain)
- [Bruhat–Tits trees](https://github.com/chrisflav/bruhat-tits/tree/1d61dd553feb2d1ed35c249298304b818765779c) · `chrisflav/bruhat-tits` · [Lean 4.19.0](https://github.com/chrisflav/bruhat-tits/blob/1d61dd553feb2d1ed35c249298304b818765779c/lean-toolchain)
- [Distributed graph algorithms](https://github.com/Shreyas4991/DGAlgorithms/tree/9c046106ad0447b2df70133c345f5c0cf10d6e83) · `Shreyas4991/DGAlgorithms` · [Lean 4.28.0](https://github.com/Shreyas4991/DGAlgorithms/blob/9c046106ad0447b2df70133c345f5c0cf10d6e83/lean-toolchain)
- [Erdős 1017 · clique partitions](https://github.com/plasma-ai/erdos-1017/tree/cf0e7c8e9f8da1a295e0e98ed819802abb80ad48) · `plasma-ai/erdos-1017` · [Lean 4.35.0-rc4](https://github.com/plasma-ai/erdos-1017/blob/cf0e7c8e9f8da1a295e0e98ed819802abb80ad48/lean-toolchain)
  - [Uniform asymptotic](https://github.com/plasma-ai/erdos-1017/blob/cf0e7c8e9f8da1a295e0e98ed819802abb80ad48/Solution.lean#L18)
- [Erdős 111 · finite subgraphs and chromatic number](https://github.com/plasma-ai/erdos-111/tree/a65c9f85709061da48af73dd3d4d1ed93c79d2aa) · `plasma-ai/erdos-111` · [Lean 4.35.0-rc3](https://github.com/plasma-ai/erdos-111/blob/a65c9f85709061da48af73dd3d4d1ed93c79d2aa/lean-toolchain)
  - [Chromatic number](https://github.com/plasma-ai/erdos-111/blob/a65c9f85709061da48af73dd3d4d1ed93c79d2aa/Solution.lean#L36)
- [Erdős 548 · Erdős–Sós conjecture](https://github.com/tadamcz/erdos548/tree/c02708a6956d7b953c2e889c8bc24a0c97796313) · `tadamcz/erdos548` · [Lean 4.28.0](https://github.com/tadamcz/erdos548/blob/c02708a6956d7b953c2e889c8bc24a0c97796313/lean-toolchain)
- [Erdős 809 · rainbow odd cycles](https://github.com/plasma-ai/erdos-809/tree/bc0cc9f49a8e251f7468f0304c051832e635e791) · `plasma-ai/erdos-809` · [Lean 4.35.0-rc3](https://github.com/plasma-ai/erdos-809/blob/bc0cc9f49a8e251f7468f0304c051832e635e791/lean-toolchain)
  - [Rainbow cycles](https://github.com/plasma-ai/erdos-809/blob/bc0cc9f49a8e251f7468f0304c051832e635e791/Solution.lean#L16)
- [Erdős Problem #811 · rainbow C₆ case for large balanced complete graphs](https://github.com/OurGoldbachProofs/erdos-811-rainbow-cycle/tree/0f22185920aa42ae44333eb31d56ee671951e81c) · `OurGoldbachProofs/erdos-811-rainbow-cycle` · [Lean 4.36.0](https://github.com/OurGoldbachProofs/erdos-811-rainbow-cycle/blob/0f22185920aa42ae44333eb31d56ee671951e81c/lean-toolchain)
- [Erdős–Stone–Simonovits and Kővári–Sós–Turán](https://github.com/mitchell-horner/ErdosStoneSimonovitsKovariSosTuran/tree/bcb332ec322fe31870d6a2d6cb9cbd1c1a366ab5) · `mitchell-horner/ErdosStoneSimonovitsKovariSosTuran` · [Lean 4.16.0-rc2](https://github.com/mitchell-horner/ErdosStoneSimonovitsKovariSosTuran/blob/bcb332ec322fe31870d6a2d6cb9cbd1c1a366ab5/lean-toolchain)
- [Four colour theorem](https://github.com/corun1024/4ct/tree/3db71e0a786a1f19be04c5266fe3d06fed216885) · `corun1024/4ct` · [Lean 4.34.0-rc2](https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/lean-toolchain)
- [Gossip protocols](https://github.com/m4lvin/Gossip-in-Lean/tree/39aa2107bcd717b22e32ede1f8ad510cca720fa7) · `m4lvin/Gossip-in-Lean` · [Lean 4.28.0](https://github.com/m4lvin/Gossip-in-Lean/blob/39aa2107bcd717b22e32ede1f8ad510cca720fa7/lean-toolchain)
- [Knight’s tours and generating functions · Knuth, exercise 210](https://github.com/kylekaba/knuth-fasc8a-ex210/tree/54412412e193ab398b202ed97ed815c3f3a9775b) · `kylekaba/knuth-fasc8a-ex210` · [Lean 4.31.0](https://github.com/kylekaba/knuth-fasc8a-ex210/blob/54412412e193ab398b202ed97ed815c3f3a9775b/lean-toolchain)
- [Matroids](https://github.com/apnelson1/Matroid/tree/3bbec1bcc3d41aa51253b05b3df5173f77240edc) · `apnelson1/Matroid` · [Lean 4.37.0-rc2](https://github.com/apnelson1/Matroid/blob/3bbec1bcc3d41aa51253b05b3df5173f77240edc/lean-toolchain)
- [One-round cycle coloring](https://github.com/suomela/2-coloring-1-round/tree/aa04b54db9a48d7a5084e263c147607af7744498) · `suomela/2-coloring-1-round` · [Lean 4.28.0](https://github.com/suomela/2-coloring-1-round/blob/aa04b54db9a48d7a5084e263c147607af7744498/lean-toolchain)
- [OpenAI mathematics · selected papers in Lean](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI) · `openai/math` · [Lean 4.34.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/lean-toolchain)
  - [Bounded treewidth and L¹ embeddings](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/Combinatorics/TreewidthL1/Main.lean#L135) · [Removing empty bags in tree decompositions](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/Combinatorics/TreewidthL1/Main.lean#L11) ([Use / 用法](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/Combinatorics/TreewidthL1/Main.lean#L153))
- [Seymour’s decomposition of regular matroids](https://github.com/Ivan-Sergeyev/seymour/tree/2769b10cb73fda17bafc0f13890dc057a2f4ff2a) · `Ivan-Sergeyev/seymour` · [Lean 4.18.0](https://github.com/Ivan-Sergeyev/seymour/blob/2769b10cb73fda17bafc0f13890dc057a2f4ff2a/lean-toolchain)
- [Small primes generate expanders on (ℤ/qℤ)* under GRH · Jao–Miller–Venkatesan](https://github.com/ToukoUrsin/jmv-expander/tree/23028dbd0f10ace67591a46f9650e7d609a9fd0e) · `ToukoUrsin/jmv-expander` · [Lean 4.36.0](https://github.com/ToukoUrsin/jmv-expander/blob/23028dbd0f10ace67591a46f9650e7d609a9fd0e/lean-toolchain)
- [Total coloring and rainbow subgraphs](https://github.com/chenle02/total-coloring-lean/tree/271735fed9fc3baef1c049012f8ab4f2b9261913) · `chenle02/total-coloring-lean` · [Lean 4.32.0](https://github.com/chenle02/total-coloring-lean/blob/271735fed9fc3baef1c049012f8ab4f2b9261913/lean-toolchain)

[↑ Top](#overview)

<a name="coloring"></a>

## Coloring and Ramsey theory · 染色与拉姆齐理论

- [Chromatic polynomial](https://github.com/anlucia/ChromaticPolynomial/tree/6fe1fcdab3684ad78cbdf08d1124b4f0fdac7a8b) · `anlucia/ChromaticPolynomial` · [Lean 4.11.0-rc1](https://github.com/anlucia/ChromaticPolynomial/blob/6fe1fcdab3684ad78cbdf08d1124b4f0fdac7a8b/lean-toolchain)
- [Erdős 111 · finite subgraphs and chromatic number](https://github.com/plasma-ai/erdos-111/tree/a65c9f85709061da48af73dd3d4d1ed93c79d2aa) · `plasma-ai/erdos-111` · [Lean 4.35.0-rc3](https://github.com/plasma-ai/erdos-111/blob/a65c9f85709061da48af73dd3d4d1ed93c79d2aa/lean-toolchain)
  - [Chromatic number](https://github.com/plasma-ai/erdos-111/blob/a65c9f85709061da48af73dd3d4d1ed93c79d2aa/Solution.lean#L36)
- [Erdős 809 · rainbow odd cycles](https://github.com/plasma-ai/erdos-809/tree/bc0cc9f49a8e251f7468f0304c051832e635e791) · `plasma-ai/erdos-809` · [Lean 4.35.0-rc3](https://github.com/plasma-ai/erdos-809/blob/bc0cc9f49a8e251f7468f0304c051832e635e791/lean-toolchain)
  - [Rainbow cycles](https://github.com/plasma-ai/erdos-809/blob/bc0cc9f49a8e251f7468f0304c051832e635e791/Solution.lean#L16)
- [Four colour theorem](https://github.com/corun1024/4ct/tree/3db71e0a786a1f19be04c5266fe3d06fed216885) · `corun1024/4ct` · [Lean 4.34.0-rc2](https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/lean-toolchain)
- [FrontierMath · Ramsey hypergraphs](https://github.com/math-inc/FrontierMathOpen-Hypergraphs/tree/0f5a301e61492e0751a9ed8a04dc946f706941a5) · `math-inc/FrontierMathOpen-Hypergraphs` · [Lean 4.28.0](https://github.com/math-inc/FrontierMathOpen-Hypergraphs/blob/0f5a301e61492e0751a9ed8a04dc946f706941a5/lean-toolchain)
- [Total coloring and rainbow subgraphs](https://github.com/chenle02/total-coloring-lean/tree/271735fed9fc3baef1c049012f8ab4f2b9261913) · `chenle02/total-coloring-lean` · [Lean 4.32.0](https://github.com/chenle02/total-coloring-lean/blob/271735fed9fc3baef1c049012f8ab4f2b9261913/lean-toolchain)
- [Erdős 173 · monochromatic triangles in plane two-colorings](https://github.com/plasma-ai/erdos-173/tree/aecd9f4346a62acacbef0f430cadd86055866207) · `plasma-ai/erdos-173` · [Lean 4.35.0](https://github.com/plasma-ai/erdos-173/blob/aecd9f4346a62acacbef0f430cadd86055866207/lean-toolchain)
  - [Monochromatic copies](https://github.com/plasma-ai/erdos-173/blob/aecd9f4346a62acacbef0f430cadd86055866207/Solution.lean#L26) · [Right triangle case](https://github.com/plasma-ai/erdos-173/blob/aecd9f4346a62acacbef0f430cadd86055866207/Solution.lean#L35)
- [Erdős 188 · planar coloring bounds 8 ≤ K* ≤ 42](https://github.com/plasma-ai/erdos-188/tree/0d6baed8b22fe454d9d2291ac096647baf476669) · `plasma-ai/erdos-188` · [Lean 4.35.0-rc4](https://github.com/plasma-ai/erdos-188/blob/0d6baed8b22fe454d9d2291ac096647baf476669/lean-toolchain)
  - [Upper bound 42](https://github.com/plasma-ai/erdos-188/blob/0d6baed8b22fe454d9d2291ac096647baf476669/Solution.lean#L19) · [Lower bound 8](https://github.com/plasma-ai/erdos-188/blob/0d6baed8b22fe454d9d2291ac096647baf476669/Solution.lean#L14)

[↑ Top](#overview)

<a name="extremal"></a>

## Extremal combinatorics · 极值组合与集合族

- [Erdős 1017 · clique partitions](https://github.com/plasma-ai/erdos-1017/tree/cf0e7c8e9f8da1a295e0e98ed819802abb80ad48) · `plasma-ai/erdos-1017` · [Lean 4.35.0-rc4](https://github.com/plasma-ai/erdos-1017/blob/cf0e7c8e9f8da1a295e0e98ed819802abb80ad48/lean-toolchain)
  - [Uniform asymptotic](https://github.com/plasma-ai/erdos-1017/blob/cf0e7c8e9f8da1a295e0e98ed819802abb80ad48/Solution.lean#L18)
- [Erdős 548 · Erdős–Sós conjecture](https://github.com/tadamcz/erdos548/tree/c02708a6956d7b953c2e889c8bc24a0c97796313) · `tadamcz/erdos548` · [Lean 4.28.0](https://github.com/tadamcz/erdos548/blob/c02708a6956d7b953c2e889c8bc24a0c97796313/lean-toolchain)
- [Erdős–Stone–Simonovits and Kővári–Sós–Turán](https://github.com/mitchell-horner/ErdosStoneSimonovitsKovariSosTuran/tree/bcb332ec322fe31870d6a2d6cb9cbd1c1a366ab5) · `mitchell-horner/ErdosStoneSimonovitsKovariSosTuran` · [Lean 4.16.0-rc2](https://github.com/mitchell-horner/ErdosStoneSimonovitsKovariSosTuran/blob/bcb332ec322fe31870d6a2d6cb9cbd1c1a366ab5/lean-toolchain)
- [Forbidden matrices](https://github.com/YaelDillies/forbidden-matrix/tree/12b158ad9e769bbef95aa44df0b5535cc6c6d797) · `YaelDillies/forbidden-matrix` · [Lean 4.33.0-rc1](https://github.com/YaelDillies/forbidden-matrix/blob/12b158ad9e769bbef95aa44df0b5535cc6c6d797/lean-toolchain)
- [Minimum degree Erdős–Ko–Rado theorem · arXiv 2407.14091](https://github.com/google-deepmind/formal-papers-2024/tree/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091) · `google-deepmind/formal-papers-2024` · [Lean 4.36.0](https://github.com/google-deepmind/formal-papers-2024/blob/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091/lean-toolchain)
  - [Minimum degree of intersecting families](https://github.com/google-deepmind/formal-papers-2024/blob/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091/Papers/arxiv_2407_14091/MainTheorem.lean#L782) ([Use / 用法](https://github.com/google-deepmind/formal-papers-2024/blob/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091/Papers/arxiv_2407_14091/MainTheorem.lean#L836)) · [Alternating binomial identity](https://github.com/google-deepmind/formal-papers-2024/blob/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091/Papers/arxiv_2407_14091/SpectralInequalities.lean#L381) ([Use / 用法](https://github.com/google-deepmind/formal-papers-2024/blob/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091/Papers/arxiv_2407_14091/SpectralInequalities.lean#L477))
- [Tournament Sperner capacity](https://github.com/JD-Jones-ASES/sperner-t7-lean/tree/0e846b6144d2c5954a983d2d97e90e02169d9809) · `JD-Jones-ASES/sperner-t7-lean` · [Lean 4.35.0-rc2](https://github.com/JD-Jones-ASES/sperner-t7-lean/blob/0e846b6144d2c5954a983d2d97e90e02169d9809/lean-toolchain)
- [Aharoni–Korman conjecture on chains and antichains](https://github.com/b-mehta/AharoniKorman/tree/ea16ed47faa49d6d815c8fb397b02e71b231781b) · `b-mehta/AharoniKorman` · [Lean 4.16.0-rc2](https://github.com/b-mehta/AharoniKorman/blob/ea16ed47faa49d6d815c8fb397b02e71b231781b/lean-toolchain)
- [Cambridge combinatorics and graph theory](https://github.com/YaelDillies/cam-combi/tree/844be46b115ffc0b8a72bec5e0423cf5397ee67a) · `YaelDillies/cam-combi` · [Lean 4.37.0-rc1](https://github.com/YaelDillies/cam-combi/blob/844be46b115ffc0b8a72bec5e0423cf5397ee67a/lean-toolchain)
- [Expander graphs](https://github.com/celioboulay/expander-graphs/tree/f977fcdab5ff18e20f796577c61a53add70f68f8) · `celioboulay/expander-graphs` · [Lean 4.31.0-rc1](https://github.com/celioboulay/expander-graphs/blob/f977fcdab5ff18e20f796577c61a53add70f68f8/lean-toolchain)
- [Fon-Der-Flaass bound for oriented graphs without induced directed 4-cycles](https://github.com/OurGoldbachProofs/fon-der-flaass-bound/tree/d68b087186f323d5e7e458e5e42547ffae2eaf9e) · `OurGoldbachProofs/fon-der-flaass-bound` · [Lean 4.36.0](https://github.com/OurGoldbachProofs/fon-der-flaass-bound/blob/d68b087186f323d5e7e458e5e42547ffae2eaf9e/lean-toolchain)
- [FrontierMath · Ramsey hypergraphs](https://github.com/math-inc/FrontierMathOpen-Hypergraphs/tree/0f5a301e61492e0751a9ed8a04dc946f706941a5) · `math-inc/FrontierMathOpen-Hypergraphs` · [Lean 4.28.0](https://github.com/math-inc/FrontierMathOpen-Hypergraphs/blob/0f5a301e61492e0751a9ed8a04dc946f706941a5/lean-toolchain)

[↑ Top](#overview)

<a name="enumeration"></a>

## Enumeration and generating functions · 计数组合与生成函数

- [Andrews–Dhar bijection](https://github.com/AxiomMath/andrews_dhar_problem/tree/83da63f4cfb460406c4d24c106bc9e476e7aff87) · `AxiomMath/andrews_dhar_problem` · [Lean 4.28.0](https://github.com/AxiomMath/andrews_dhar_problem/blob/83da63f4cfb460406c4d24c106bc9e476e7aff87/lean-toolchain)
- [Berkovich–Uncu partition bijection](https://github.com/AxiomMath/BerkovichUncu/tree/4edf19b8d83fbed7a54dd0e1adc39af7ffb3cf47) · `AxiomMath/BerkovichUncu` · [Lean 4.36.0](https://github.com/AxiomMath/BerkovichUncu/blob/4edf19b8d83fbed7a54dd0e1adc39af7ffb3cf47/lean-toolchain)
- [Chebyshev quotients and Dyck paths](https://github.com/AxiomMath/Biswal/tree/62c945fb6c06ac2f915bbfd7521e6c807e47e92a) · `AxiomMath/Biswal` · [Lean 4.28.0](https://github.com/AxiomMath/Biswal/blob/62c945fb6c06ac2f915bbfd7521e6c807e47e92a/lean-toolchain)
- [Counting weakly Γ-free binary matrices](https://github.com/coldbean-s/gamma-free-matrices/tree/df7cfd3a6bdf168551193596821032f87841bf59) · `coldbean-s/gamma-free-matrices` · [Lean 4.19.0](https://github.com/coldbean-s/gamma-free-matrices/blob/df7cfd3a6bdf168551193596821032f87841bf59/lean-toolchain)
- [Demazure products and permutations](https://github.com/npflueger/demazure/tree/85c60aa6d49f1f1d701ec714ad8a681706087695) · `npflueger/demazure` · [Lean 4.31.0-rc2](https://github.com/npflueger/demazure/blob/85c60aa6d49f1f1d701ec714ad8a681706087695/lean-toolchain)
- [Fractional Gaussian binomial coefficients](https://github.com/AxiomMath/QBinomialTrace/tree/78101ae7e977d8c415c05bf7c3aafd548120ca8f) · `AxiomMath/QBinomialTrace` · [Lean 4.36.0](https://github.com/AxiomMath/QBinomialTrace/blob/78101ae7e977d8c415c05bf7c3aafd548120ca8f/lean-toolchain)
- [Generating functions](https://github.com/Julian/generatingfunctionology.lean/tree/6d1998e1de117018ba9ad475c801e55b4751272b) · `Julian/generatingfunctionology.lean` · [Lean 4.14.0-rc2](https://github.com/Julian/generatingfunctionology.lean/blob/6d1998e1de117018ba9ad475c801e55b4751272b/lean-toolchain)
- [Knight’s tours and generating functions · Knuth, exercise 210](https://github.com/kylekaba/knuth-fasc8a-ex210/tree/54412412e193ab398b202ed97ed815c3f3a9775b) · `kylekaba/knuth-fasc8a-ex210` · [Lean 4.31.0](https://github.com/kylekaba/knuth-fasc8a-ex210/blob/54412412e193ab398b202ed97ed815c3f3a9775b/lean-toolchain)
- [Lower bounds for God’s number of the 4×4×4 Rubik’s Cube](https://github.com/jamf999/rubik-4x4-gods-number-lower-bounds/tree/b5855938971520ad48583e8715552a8f67d4e88d/lean) · `jamf999/rubik-4x4-gods-number-lower-bounds` · [Lean 4.37.1](https://github.com/jamf999/rubik-4x4-gods-number-lower-bounds/blob/b5855938971520ad48583e8715552a8f67d4e88d/lean/lean-toolchain)
- [Manyama’s two permutation-counting conjectures (OEIS A179967)](https://github.com/OurGoldbachProofs/oeis-a179967/tree/d07192294cfeee92d0fa4ec6abd7f9f7bccb16f5) · `OurGoldbachProofs/oeis-a179967` · [Lean 4.36.0](https://github.com/OurGoldbachProofs/oeis-a179967/blob/d07192294cfeee92d0fa4ec6abd7f9f7bccb16f5/lean-toolchain)
- [Narayana transforms and stack sorting](https://github.com/AxiomMath/LogNarayana/tree/1fe271f9c93ae4f14dff388e46bc66218cdd1ece) · `AxiomMath/LogNarayana` · [Lean 4.36.0](https://github.com/AxiomMath/LogNarayana/blob/1fe271f9c93ae4f14dff388e46bc66218cdd1ece/lean-toolchain)
- [Pentagonal number theorem](https://github.com/wwylele/PentagonalNumberTheorem/tree/07ed8a020453aa406d73801182c7ce85c7c9d4cc) · `wwylele/PentagonalNumberTheorem` · [Lean 4.26.0-rc2](https://github.com/wwylele/PentagonalNumberTheorem/blob/07ed8a020453aa406d73801182c7ce85c7c9d4cc/lean-toolchain)
- [Pólya enumeration](https://github.com/Luka-O/polya-enumeration-theorem/tree/027611ac628679716ac1fbd6135dd8d59e63be40) · `Luka-O/polya-enumeration-theorem` · [Lean 4.14.0-rc2](https://github.com/Luka-O/polya-enumeration-theorem/blob/027611ac628679716ac1fbd6135dd8d59e63be40/lean-toolchain)
- [Rational dinv via quadratic forms](https://github.com/AxiomMath/quadratic-dinv/tree/0cf4aefe1accd06a1a862fad2b7bcd7af914728d) · `AxiomMath/quadratic-dinv` · [Lean 4.28.0](https://github.com/AxiomMath/quadratic-dinv/blob/0cf4aefe1accd06a1a862fad2b7bcd7af914728d/lean-toolchain)
- [Reciprocals of partition polynomials](https://github.com/AxiomMath/PartitionPolynomial/tree/b2a9e8d75cc76e5c432f15f668c18826a9abab80) · `AxiomMath/PartitionPolynomial` · [Lean 4.28.0](https://github.com/AxiomMath/PartitionPolynomial/blob/b2a9e8d75cc76e5c432f15f668c18826a9abab80/lean-toolchain)
- [Record compositions of alternating permutations](https://github.com/AxiomMath/record-compositions/tree/b1067cc48c378499be944d693c1665e5e9abd18e) · `AxiomMath/record-compositions` · [Lean 4.31.0](https://github.com/AxiomMath/record-compositions/blob/b1067cc48c378499be944d693c1665e5e9abd18e/lean-toolchain)
- [Special numbers from Concrete Mathematics](https://github.com/provables/special-numbers/tree/b898f6f675b0eae7d52eb410d0c02f214b996713) · `provables/special-numbers` · [Lean 4.15.0](https://github.com/provables/special-numbers/blob/b898f6f675b0eae7d52eb410d0c02f214b996713/lean-toolchain)
- [Stanley’s Enumerative Combinatorics](https://github.com/AxiomMath/EnumerativeCombinatorics/tree/21382f1a5df31de0b713e59fd2bd0f8318cd6bfa) · `AxiomMath/EnumerativeCombinatorics` · [Lean 4.33.0](https://github.com/AxiomMath/EnumerativeCombinatorics/blob/21382f1a5df31de0b713e59fd2bd0f8318cd6bfa/lean-toolchain)
- [CombiBench · combinatorics problems](https://github.com/MoonshotAI/CombiBench/tree/c67e4213597b1477351d9ef5ca37fb622084cc78/lean) · `MoonshotAI/CombiBench` · [Lean 4.24.0](https://github.com/MoonshotAI/CombiBench/blob/c67e4213597b1477351d9ef5ca37fb622084cc78/lean/lean-toolchain)
- [Coxeter frieze patterns](https://github.com/Antoine-dSG/frieze_patterns/tree/4e921473387f925942f0b95f3853c59b33670282) · `Antoine-dSG/frieze_patterns` · [Lean 4.10.0-rc2](https://github.com/Antoine-dSG/frieze_patterns/blob/4e921473387f925942f0b95f3853c59b33670282/lean-toolchain)
- [Hypergraph matching polynomials and zero-free polydiscs](https://github.com/OurGoldbachProofs/hypergraph-matching-tools/tree/10785dc0ff17c0b869a70626ed48739b3192ea14) · `OurGoldbachProofs/hypergraph-matching-tools` · [Lean 4.36.0](https://github.com/OurGoldbachProofs/hypergraph-matching-tools/blob/10785dc0ff17c0b869a70626ed48739b3192ea14/lean-toolchain)
- [Labeled posets and topologies on 21 points, counted](https://github.com/LimLi0930/posets-and-topologies-21/tree/c63d5524fa11747b159c3024415f9ebb3d6d209e) · `LimLi0930/posets-and-topologies-21` · [Lean 4.19.0](https://github.com/LimLi0930/posets-and-topologies-21/blob/c63d5524fa11747b159c3024415f9ebb3d6d209e/lean-toolchain)
- [Odd values of the partition function](https://github.com/AxiomMath/PartitionZheng/tree/9bfb4326c4ea1e00016a842d7cc145e5c4e0684a) · `AxiomMath/PartitionZheng` · [Lean 4.34.0-rc2](https://github.com/AxiomMath/PartitionZheng/blob/9bfb4326c4ea1e00016a842d7cc145e5c4e0684a/lean-toolchain)
- [Parity of partition numbers](https://github.com/AxiomMath/NewmanParity/tree/bf2d97629a00fdf68175442a1908b1cbf6ce7f45) · `AxiomMath/NewmanParity` · [Lean 4.37.0-rc2](https://github.com/AxiomMath/NewmanParity/blob/bf2d97629a00fdf68175442a1908b1cbf6ce7f45/lean-toolchain)
- [q-series theory](https://github.com/AxiomMath/QSeriesLib/tree/17dee1264538f988d6a2c1aeb028b417601bfe84) · `AxiomMath/QSeriesLib` · [Lean 4.34.0-rc1](https://github.com/AxiomMath/QSeriesLib/blob/17dee1264538f988d6a2c1aeb028b417601bfe84/lean-toolchain)
- [Rogers–Ramanujan identities](https://github.com/AxiomMath/RR_a3/tree/a732b1a5e38bba7af39a344ed627f903c79b0ba0) · `AxiomMath/RR_a3` · [Lean 4.33.0-rc2](https://github.com/AxiomMath/RR_a3/blob/a732b1a5e38bba7af39a344ed627f903c79b0ba0/lean-toolchain)
- [Rogers–Ramanujan identities and q-series](https://github.com/AxiomMath/RogersRamanujan/tree/dd2ad2fe532b84a189812a30e3d3aec15a87eb60) · `AxiomMath/RogersRamanujan` · [Lean 4.36.0](https://github.com/AxiomMath/RogersRamanujan/blob/dd2ad2fe532b84a189812a30e3d3aec15a87eb60/lean-toolchain)
- [Rogers–Ramanujan identities from algebraic curves](https://github.com/AxiomMath/HJO/tree/6a58dfa6ab98bd35d841cb2cf8fd9081f62fad03) · `AxiomMath/HJO` · [Lean 4.34.0-rc1](https://github.com/AxiomMath/HJO/blob/6a58dfa6ab98bd35d841cb2cf8fd9081f62fad03/lean-toolchain)
- [Upper bounds for superpermutations](https://github.com/jaypantone/superperm-upper-43-80/tree/c8fb7ffdd69be1375580710ae11b47a295b1f0f6) · `jaypantone/superperm-upper-43-80` · [Lean 4.31.0](https://github.com/jaypantone/superperm-upper-43-80/blob/c8fb7ffdd69be1375580710ae11b47a295b1f0f6/lean-toolchain)

[↑ Top](#overview)

<a name="matroids"></a>

## Matroids and ordered sets · 拟阵与偏序集

- [Aharoni–Korman conjecture on chains and antichains](https://github.com/b-mehta/AharoniKorman/tree/ea16ed47faa49d6d815c8fb397b02e71b231781b) · `b-mehta/AharoniKorman` · [Lean 4.16.0-rc2](https://github.com/b-mehta/AharoniKorman/blob/ea16ed47faa49d6d815c8fb397b02e71b231781b/lean-toolchain)
- [Labeled posets and topologies on 21 points, counted](https://github.com/LimLi0930/posets-and-topologies-21/tree/c63d5524fa11747b159c3024415f9ebb3d6d209e) · `LimLi0930/posets-and-topologies-21` · [Lean 4.19.0](https://github.com/LimLi0930/posets-and-topologies-21/blob/c63d5524fa11747b159c3024415f9ebb3d6d209e/lean-toolchain)
- [Matroids](https://github.com/apnelson1/Matroid/tree/3bbec1bcc3d41aa51253b05b3df5173f77240edc) · `apnelson1/Matroid` · [Lean 4.37.0-rc2](https://github.com/apnelson1/Matroid/blob/3bbec1bcc3d41aa51253b05b3df5173f77240edc/lean-toolchain)
- [Seymour’s decomposition of regular matroids](https://github.com/Ivan-Sergeyev/seymour/tree/2769b10cb73fda17bafc0f13890dc057a2f4ff2a) · `Ivan-Sergeyev/seymour` · [Lean 4.18.0](https://github.com/Ivan-Sergeyev/seymour/blob/2769b10cb73fda17bafc0f13890dc057a2f4ff2a/lean-toolchain)

[↑ Top](#overview)

<a name="discrete-geometry"></a>

## Discrete geometry · 离散几何

- [Binary X-rays and counting bounds](https://github.com/JD-Jones-ASES/x-ray-lean/tree/c0a7d9f6119ed1126a292081689fdf8927ac12ea) · `JD-Jones-ASES/x-ray-lean` · [Lean 4.33.0](https://github.com/JD-Jones-ASES/x-ray-lean/blob/c0a7d9f6119ed1126a292081689fdf8927ac12ea/lean-toolchain)
- [Erdős planar unit distances · fixed power gain conditional on two hypotheses](https://github.com/logical-intelligence/erdos-unit-distance/tree/b6493074dd103ca32ea4f5e9b0bc9cb3a0379f2e) · `logical-intelligence/erdos-unit-distance` · [Lean 4.29.1](https://github.com/logical-intelligence/erdos-unit-distance/blob/b6493074dd103ca32ea4f5e9b0bc9cb3a0379f2e/lean-toolchain)
- [Erdős unit distances · Alpöge’s work on the uniform-constant conjecture](https://github.com/kim-em/erdos-unit-distance/tree/d748fd08b40a72f61e982325f2f0599228ca08b3) · `kim-em/erdos-unit-distance` · [Lean 4.32.2](https://github.com/kim-em/erdos-unit-distance/blob/d748fd08b40a72f61e982325f2f0599228ca08b3/lean-toolchain)
- [Aperiodic monotiles](https://github.com/jsm28/AperiodicMonotilesLean/tree/19f004bf8fbcbfc2df810875010038f86594104e) · `jsm28/AperiodicMonotilesLean` · [Lean 4.37.0-rc1](https://github.com/jsm28/AperiodicMonotilesLean/blob/19f004bf8fbcbfc2df810875010038f86594104e/lean-toolchain)
- [Counting lattice triangles](https://github.com/AxiomMath/paucity/tree/445e6b5aad65472fb7a0658798075ea8caa87b9a) · `AxiomMath/paucity` · [Lean 4.33.0-rc1](https://github.com/AxiomMath/paucity/blob/445e6b5aad65472fb7a0658798075ea8caa87b9a/lean-toolchain)
- [Eight-dimensional sphere packing · E₈ lattice](https://github.com/thefundamentaltheor3m/Sphere-Packing-Lean/tree/9cc76ab7daf2fb673bdd8b27802f570042aaa890) · `thefundamentaltheor3m/Sphere-Packing-Lean` · [Lean 4.37.0-rc1](https://github.com/thefundamentaltheor3m/Sphere-Packing-Lean/blob/9cc76ab7daf2fb673bdd8b27802f570042aaa890/lean-toolchain)
  - [E₈ packing density](https://github.com/thefundamentaltheor3m/Sphere-Packing-Lean/blob/9cc76ab7daf2fb673bdd8b27802f570042aaa890/SpherePacking/Basic/E8.lean#L673) · [E₈ fundamental domain volume](https://github.com/thefundamentaltheor3m/Sphere-Packing-Lean/blob/9cc76ab7daf2fb673bdd8b27802f570042aaa890/SpherePacking/Basic/E8.lean#L648) ([Use / 用法](https://github.com/thefundamentaltheor3m/Sphere-Packing-Lean/blob/9cc76ab7daf2fb673bdd8b27802f570042aaa890/SpherePacking/Basic/E8.lean#L670))
- [Erdős Problem #953 · area lower bound for planar sets avoiding integer distances](https://github.com/OurGoldbachProofs/erdos-p953/tree/55193b89e8e40d000c30ceb302d329c4d84727c2) · `OurGoldbachProofs/erdos-p953` · [Lean 4.36.0](https://github.com/OurGoldbachProofs/erdos-p953/blob/55193b89e8e40d000c30ceb302d329c4d84727c2/lean-toolchain)
- [Erdős problem collection](https://github.com/AxiomMath/erdos-public/tree/3ccf48c78b9df4aa26e1b2f90058bdd3f61da1ab) · `AxiomMath/erdos-public` · [Lean 4.27.0](https://github.com/AxiomMath/erdos-public/blob/3ccf48c78b9df4aa26e1b2f90058bdd3f61da1ab/lean-toolchain)
  - [Erdős 209 · counterexample](https://github.com/AxiomMath/erdos-public/blob/3ccf48c78b9df4aa26e1b2f90058bdd3f61da1ab/Erdos/Erdos209/solution.lean#L1191)
- [Lattice triangles](https://github.com/AxiomMath/lattice-triangle/tree/102f7c7e511c65080ae26639c04af2d4c2571b4c) · `AxiomMath/lattice-triangle` · [Lean 4.34.0-rc2](https://github.com/AxiomMath/lattice-triangle/blob/102f7c7e511c65080ae26639c04af2d4c2571b4c/lean-toolchain)
- [Main theorem of polytopes](https://github.com/Jun2M/Main-theorem-of-polytopes/tree/1cf5a280987b5f53b4ddf185979ba02ac9f9e76a) · `Jun2M/Main-theorem-of-polytopes` · [Lean 4.7.0-rc2](https://github.com/Jun2M/Main-theorem-of-polytopes/blob/1cf5a280987b5f53b4ddf185979ba02ac9f9e76a/lean-toolchain)
- [Pick’s theorem](https://github.com/rkirov/jordan_pick/tree/2f997357a47a732b5e5afb7e42857c6225649845) · `rkirov/jordan_pick` · [Lean 4.32.2](https://github.com/rkirov/jordan_pick/blob/2f997357a47a732b5e5afb7e42857c6225649845/lean-toolchain)

[↑ Top](#overview)

<a name="boolean"></a>

## Boolean functions · 布尔函数分析

- [Analysis of Boolean functions](https://github.com/roos-j/lean-booleanfun/tree/3a75a656104e18dec6169c3f06f340ed9da43370) · `roos-j/lean-booleanfun` · [Lean 4.34.0-rc2](https://github.com/roos-j/lean-booleanfun/blob/3a75a656104e18dec6169c3f06f340ed9da43370/lean-toolchain)
- [Sensitivity conjecture](https://github.com/SamuelSchlesinger/sensitivity-conjecture/tree/9d2cff46ed11b43973a38d6150cf74dc8ab9a751) · `SamuelSchlesinger/sensitivity-conjecture` · [Lean 4.28.0](https://github.com/SamuelSchlesinger/sensitivity-conjecture/blob/9d2cff46ed11b43973a38d6150cf74dc8ab9a751/lean-toolchain)
- [Symmetric q-stability for balanced functions on the discrete cube · 1/2 ≤ q ≤ 9](https://github.com/google-research/symmetric-q-stability-lean/tree/d891d0d792fccc54fb9d4cd7a61ac6756678141d) · `google-research/symmetric-q-stability-lean` · [Lean 4.33.1](https://github.com/google-research/symmetric-q-stability-lean/blob/d891d0d792fccc54fb9d4cd7a61ac6756678141d/lean-toolchain)
- [Binary decision diagrams](https://github.com/eshelyaron/lean4-bdd/tree/e270e1568614a43ebdb1aeb41ab1fc82edaef353) · `eshelyaron/lean4-bdd` · [Lean 4.32.0](https://github.com/eshelyaron/lean4-bdd/blob/e270e1568614a43ebdb1aeb41ab1fc82edaef353/lean-toolchain)

[↑ Top](#overview)

<a name="games"></a>

## Combinatorial games and surreal numbers · 组合博弈与超实数

- [Combinatorial games](https://github.com/vihdzp/combinatorial-games/tree/8bb7cc8dbb21e7a060a3de0af3a7cc1df59d18d9) · `vihdzp/combinatorial-games` · [Lean 4.37.0-rc2](https://github.com/vihdzp/combinatorial-games/blob/8bb7cc8dbb21e7a060a3de0af3a7cc1df59d18d9/lean-toolchain)
- [Conway’s refinement conjecture for omnific integers](https://github.com/gaearon/conway-refinement/tree/860ddaf65f944ef5ec1ee8d4fb20a3d05457b217) · `gaearon/conway-refinement` · [Lean 4.31.0](https://github.com/gaearon/conway-refinement/blob/860ddaf65f944ef5ec1ee8d4fb20a3d05457b217/lean-toolchain)
- [Permutation-avoidance game · second-player win for every pattern length k ≥ 3](https://github.com/OurGoldbachProofs/permutation-avoidance-game/tree/69b1f0a6824d168227f306c3a59172a95d511d74) · `OurGoldbachProofs/permutation-avoidance-game` · [Lean 4.36.0](https://github.com/OurGoldbachProofs/permutation-avoidance-game/blob/69b1f0a6824d168227f306c3a59172a95d511d74/lean-toolchain)
- [Chip firing and Riemann–Roch for graphs](https://github.com/DhyeyMavani2003/chip-firing-with-lean/tree/5b422d855c02af60591121ba7c11b5e8242542b8) · `DhyeyMavani2003/chip-firing-with-lean` · [Lean 4.34.0-rc2](https://github.com/DhyeyMavani2003/chip-firing-with-lean/blob/5b422d855c02af60591121ba7c11b5e8242542b8/lean-toolchain)
- [Lower bounds for God’s number of the 4×4×4 Rubik’s Cube](https://github.com/jamf999/rubik-4x4-gods-number-lower-bounds/tree/b5855938971520ad48583e8715552a8f67d4e88d/lean) · `jamf999/rubik-4x4-gods-number-lower-bounds` · [Lean 4.37.1](https://github.com/jamf999/rubik-4x4-gods-number-lower-bounds/blob/b5855938971520ad48583e8715552a8f67d4e88d/lean/lean-toolchain)

[↑ Top](#overview)

<a name="sequences"></a>

## Discrete structures and sequences · 离散结构与序列

- [Combinatorics extensions to Mathlib](https://github.com/project-numina/combinatorics/tree/9305ba6809f7a83de851216bf151c3777d6b14e3) · `project-numina/combinatorics` · [Lean 4.19.0-rc3](https://github.com/project-numina/combinatorics/blob/9305ba6809f7a83de851216bf151c3777d6b14e3/lean-toolchain)
- [Kaprekar dynamics in odd bases](https://github.com/AxiomMath/kaprekar4/tree/f12933244588070ec6f1132b081a88e84201d8dd) · `AxiomMath/kaprekar4` · [Lean 4.36.0](https://github.com/AxiomMath/kaprekar4/blob/f12933244588070ec6f1132b081a88e84201d8dd/lean-toolchain)
- [OEIS integer sequences](https://github.com/provables/sequencelib/tree/dfb06c18bba196b5aa5bcb3725fe9d201fb9a61a) · `provables/sequencelib` · [Lean 4.30.0](https://github.com/provables/sequencelib/blob/dfb06c18bba196b5aa5bcb3725fe9d201fb9a61a/lean-toolchain)
- [Two-fold Langford sequences](https://github.com/JD-Jones-ASES/l2-lean/tree/c4cbeafac7e44ebcbbee9a8839f70278bb19b6ab) · `JD-Jones-ASES/l2-lean` · [Lean 4.35.0-rc2](https://github.com/JD-Jones-ASES/l2-lean/blob/c4cbeafac7e44ebcbbee9a8839f70278bb19b6ab/lean-toolchain)
- [Upper bounds for superpermutations](https://github.com/jaypantone/superperm-upper-43-80/tree/c8fb7ffdd69be1375580710ae11b47a295b1f0f6) · `jaypantone/superperm-upper-43-80` · [Lean 4.31.0](https://github.com/jaypantone/superperm-upper-43-80/blob/c8fb7ffdd69be1375580710ae11b47a295b1f0f6/lean-toolchain)
- [Array swaps and permutations](https://github.com/somombo/swaps-perm/tree/bd51359b6e432a09e3c04f17928455e7af2fe59d) · `somombo/swaps-perm` · [Lean 4.7.0](https://github.com/somombo/swaps-perm/blob/bd51359b6e432a09e3c04f17928455e7af2fe59d/lean-toolchain)
- [Demazure products and permutations](https://github.com/npflueger/demazure/tree/85c60aa6d49f1f1d701ec714ad8a681706087695) · `npflueger/demazure` · [Lean 4.31.0-rc2](https://github.com/npflueger/demazure/blob/85c60aa6d49f1f1d701ec714ad8a681706087695/lean-toolchain)
- [Effective Mordell, recurrence sequences and sum–product bounds · Levent Alpöge et al. (mirror)](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03) · `Deicyde/alpoge-dec14` · [Lean 4.34.1](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/lean-toolchain)
  - [Positivity of recurrence sequences](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/SkolemPositivityProved.lean#L55) · [Skolem problem](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/SkolemProblemProved.lean#L43)
- [Narayana transforms and stack sorting](https://github.com/AxiomMath/LogNarayana/tree/1fe271f9c93ae4f14dff388e46bc66218cdd1ece) · `AxiomMath/LogNarayana` · [Lean 4.36.0](https://github.com/AxiomMath/LogNarayana/blob/1fe271f9c93ae4f14dff388e46bc66218cdd1ece/lean-toolchain)
- [Record compositions of alternating permutations](https://github.com/AxiomMath/record-compositions/tree/b1067cc48c378499be944d693c1665e5e9abd18e) · `AxiomMath/record-compositions` · [Lean 4.31.0](https://github.com/AxiomMath/record-compositions/blob/b1067cc48c378499be944d693c1665e5e9abd18e/lean-toolchain)
- [Zhi-Wei Sun’s conjectures · proofs and refutations for 13 OEIS entries](https://github.com/OurGoldbachProofs/zhi-wei-sun-conjectures/tree/b91c537bd7e024e829f2de4cfc4220640de391c1) · `OurGoldbachProofs/zhi-wei-sun-conjectures` · [Lean 4.36.0](https://github.com/OurGoldbachProofs/zhi-wei-sun-conjectures/blob/b91c537bd7e024e829f2de4cfc4220640de391c1/lean-toolchain)

[↑ Top](#overview)
