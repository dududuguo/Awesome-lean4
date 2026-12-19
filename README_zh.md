<!-- Generated from highlights.json, topics.json and data/*.json with python code/awesome.py --readme -->
# Awesome Lean 4

[![MIT License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

**按[学科](#数学领域)浏览 Lean 4 数学库、基准题集和形式化证明。** 每个条目都附有源码快照和 Lean 版本。可[按关键词或版本检索](docs/usage.md#catalog)，也可查看[引理调用示例](docs/examples.md)。

**501** 个项目 · **482** 个仓库 · **85** 个研究方向 · **133** 个声明链接 · **26** 个调用示例 · **27** 个 Lean MCP 服务

一个仓库可以包含多个 Lean 项目。[目录](catalog.json)按项目根目录计数，同一项目跨学科收录时只计一次。

[English](README.md) · [Lean MCP 工具](#lean-mcp-工具) · [按团队查找](docs/teams.md) · [使用说明](docs/usage.md) · [更新日志](CHANGELOG.md) · [提交你的仓库](CONTRIBUTING.md)

## 2026-12-16 新增的 39 个仓库

- **[6 个库与自动化工具](docs/collections.md#libraries)** · [Batteries](https://github.com/leanprover-community/batteries/tree/18769424d1fbdc9c879be31a1c59d2f3aa5622b1) · [Aesop](https://github.com/leanprover-community/aesop/tree/ca855b22e68cfea2e5c1c10cc7df40ed293e1cc2) · [Duper](https://github.com/leanprover-community/duper/tree/0958200fe25740c5a171bb2bf67559d631165d59) · [Lean-auto](https://github.com/leanprover-community/lean-auto/tree/1b07c5c089785e5811165f2c67d11ec3ffb3e58c) · [LeanHammer](https://github.com/JOSHCLUNE/LeanHammer/tree/93ab54b694b29352ac4a5862cd218a314c4501bd) · [Lean-SMT](https://github.com/ufmg-smite/lean-smt/tree/0377cb93f787805f8b39f1713e35bca1e6e25c24)
- **[5 个基准题集](docs/collections.md#benchmarks)** · [PutnamBench](https://github.com/trishullab/PutnamBench/tree/5fb50bbcdc24954889e571005dee91c199384360/lean4) · [miniF2F](https://github.com/yangky11/miniF2F-lean4/tree/5746b7d6c47855ce1294bed87329618ff7f1bc31) · [ProofNet](https://github.com/rahul3613/ProofNet-lean4/tree/6deae98b38954dadf732746d023e8be65c56f246) · [CombiBench](https://github.com/MoonshotAI/CombiBench/tree/c67e4213597b1477351d9ef5ca37fb622084cc78/lean) · [LeanEuclid](https://github.com/loganrjmurphy/LeanEuclid/tree/33a72c0fa83914202532998a2e7b8771295c3cc7)

<details>
<summary>按学科查看 28 个研究项目</summary>

| 学科 | 研究项目 |
| --- | --- |
| [数论](docs/number-theory.md) | [素数间隔 ≤ 186（依赖三条输入公理）](https://github.com/openai/PrimeGaps186/tree/61340d0b74163003b32756bb16e91d9209a5e330) · [素数之间的长间隔](https://github.com/openai/LongGapsBetweenPrimes/tree/03a1190d0bc5502d9f54eeb60ad3e45e22b0df0b) · [Mazur 有理挠点定理（进行中）](https://github.com/Vilin97/MazurTheorem/tree/9327963d4ec14fba49c7b14b004fd00707ffc2e9) |
| [代数与代数几何](docs/algebra.md) | [Anderson 的局部环反例](https://github.com/frenzymath/Anderson-Conjecture/tree/b8bd37b72ced46bb2d52fef583b8656a29019d3c) |
| [分析与偏微分方程](docs/analysis.md) | [Mandelbrot 集的连通性](https://github.com/girving/ray/tree/75d38a904591d9ae222c5ee99952815ef07b60d9) · [随机均匀化](https://github.com/scottnarmstrong/CoarseGraining/tree/310d1a6bab3ba2d398cdaffec32f3c9d4b5a24be) · [Grad 猜想的反例](https://github.com/lukasliehr/Grad-Conjecture/tree/1b2d0c1e8e06fbabd1c388f2c87238215c8bb0f7) |
| [组合与图论](docs/combinatorics.md) | [四色定理](https://github.com/corun1024/4ct/tree/3db71e0a786a1f19be04c5266fe3d06fed216885) · [圈双覆盖](https://github.com/openai/cdc-lean/tree/577e9d9ea326d520f80672ee69b830bf1d513df5) · [OEIS 整数序列](https://github.com/provables/sequencelib/tree/dfb06c18bba196b5aa5bcb3725fe9d201fb9a61a) · [和积猜想（有条件）](https://github.com/mathlib-initiative/sum_product/tree/80e4127a67742659d521466204c6d2d7e0ca2b3f) · [Erdős 单位距离的固定幂次改进（依赖两个假设）](https://github.com/logical-intelligence/erdos-unit-distance/tree/b6493074dd103ca32ea4f5e9b0bc9cb3a0379f2e) · [平衡函数的对称 q 稳定性（1/2 ≤ q ≤ 9）](https://github.com/google-research/symmetric-q-stability-lean/tree/d891d0d792fccc54fb9d4cd7a61ac6756678141d) |
| [几何与拓扑](docs/geometry.md) | [Hopf 问题](https://github.com/plby/HopfProblem/tree/9ac8a456b526527837d7082ff775213ca8bc9809) · [Calabi 猜想](https://github.com/wxkj99/calabi-yau/tree/91b1ddf000c7028bc42ae6102eba0e2042eb37ff) · [微分几何与 Ricci 流](https://github.com/qinz1yang/differential-geometry/tree/260d78bde1734eea2c25ed8b015c254d680f481f) · [三维黏性挂谷集](https://github.com/M32026/3d-sticky-kakeya/tree/f9d15cd69ba86ac70a3299413a2a78d763733b74) · [11 个正方形的最优装填（native_decide）](https://github.com/Queuingtheorydotcom/11SquaresFormalized/tree/cdc746ed907d258057c283aeb6d077cb2c27e349) |
| [概率与统计](docs/probability.md) | [统计理论](https://github.com/StatLean/Stat-Lean/tree/b972a0814e305fc132179660e3b2f9f1bfaf5b92) · [Walsh 随机积分](https://github.com/chenle02/walsh-integral-lean/tree/f157a015736c858563144d58cfa4b05abd347d98) |
| [机器学习](docs/learning.md) | [TorchLean](https://github.com/lean-dojo/TorchLean/tree/4f43acc1bd285397f721579fff52185afc554df2) · [统计学习理论](https://github.com/YuanheZ/lean-stat-learning-theory/tree/d0f506f0a695018265dccb33bcb05e2f5ca1c876) |
| [优化与应用数学](docs/applied.md) | [经济均衡](https://github.com/LeanEconomics/LeanEconomics/tree/d349b23e5a3aa7c1c5b578d9f9e02c420aa05523) |
| [逻辑与数学基础](docs/logic.md) | [由排中律推导 ZF 的一致性](https://github.com/digama0/ConZF/tree/ac9f5938defe171bcdbef7e5469bc4a489392c17) · [拓扑空间的模型范畴](https://github.com/joelriou/topcat-model-category/tree/6c0c356fea469689fe76baeb47ba773460dfacee) |
| [数学物理](docs/physics.md) | [量子信息论](https://github.com/QuAIR/Lean-QIT/tree/8a931d4bda61ba503cfc0728704cfef5dedf2cff) · [正有限维空间中的 SIC-POVM](https://github.com/marozols/SIC-existence/tree/91e3a438beb8dd4f580fd56195479981f0db49bd) |
| [综合数学库与题集](docs/collections.md) | [OpenAI 的十项数学与理论计算机科学成果](https://github.com/openai/ten-proofs/tree/94bc0feb6a9ff12c7d31d6de640a725c9d43d2b6) |

</details>

## 数学领域

| 领域 | 研究方向 |
| --- | --- |
| **数论** | [素数分布与筛法](docs/number-theory.md#primes) · [ζ 函数与 L 函数](docs/number-theory.md#zeta) · [费马大定理](docs/number-theory.md#flt) · [模形式](docs/number-theory.md#modular-forms) · [整数分拆与 q 级数](docs/number-theory.md#partitions) · [代数数论与类域论](docs/number-theory.md#number-fields) · [丢番图问题与算术几何](docs/number-theory.md#diophantine) · [算术函数与整数序列](docs/number-theory.md#arithmetic) · [无理性与超越数](docs/number-theory.md#irrationality) · [指数和](docs/number-theory.md#exponential-sums) |
| **代数与代数几何** | [群论](docs/algebra.md#groups) · [环与域](docs/algebra.md#rings) · [多项式与计算代数](docs/algebra.md#polynomial) · [线性代数与张量](docs/algebra.md#linear) · [李代数与表示论](docs/algebra.md#lie) · [簇代数](docs/algebra.md#cluster) · [概形与上同调](docs/algebra.md#schemes) · [代数簇与双有理几何](docs/algebra.md#birational) · [导出范畴与稳定性](docs/algebra.md#stability) |
| **分析与偏微分方程** | [实分析与微积分](docs/analysis.md#real) · [复分析与级数](docs/analysis.md#complex) · [傅里叶分析与调和分析](docs/analysis.md#fourier) · [泛函分析与算子理论](docs/analysis.md#operators) · [测度与遍历理论](docs/analysis.md#measure) · [插值与逼近](docs/analysis.md#interpolation) · [偏微分方程与正则性](docs/analysis.md#pde) · [流体力学与纳维–斯托克斯方程](docs/analysis.md#fluids) |
| **组合与图论** | [加法组合](docs/combinatorics.md#additive) · [图论与网络](docs/combinatorics.md#graph) · [染色与拉姆齐理论](docs/combinatorics.md#coloring) · [极值组合与集合族](docs/combinatorics.md#extremal) · [计数组合与生成函数](docs/combinatorics.md#enumeration) · [拟阵与偏序集](docs/combinatorics.md#matroids) · [离散几何](docs/combinatorics.md#discrete-geometry) · [布尔函数分析](docs/combinatorics.md#boolean) · [组合博弈与超实数](docs/combinatorics.md#games) · [离散结构与序列](docs/combinatorics.md#sequences) |
| **几何与拓扑** | [欧氏几何](docs/geometry.md#euclidean) · [球堆积与格](docs/geometry.md#packings) · [凸几何与多面体](docs/geometry.md#convex) · [挂谷与几何拉姆齐理论](docs/geometry.md#incidence) · [拓扑与同伦论](docs/geometry.md#topology) · [流形与微分拓扑](docs/geometry.md#manifolds) |
| **概率与统计** | [概率论基础](docs/probability.md#foundations) · [集中不等式](docs/probability.md#concentration) · [随机矩阵](docs/probability.md#random-matrices) · [随机过程与随机分析](docs/probability.md#processes) · [随机游走与马尔可夫链](docs/probability.md#markov) · [极限定理与极值理论](docs/probability.md#limits) · [统计推断与高维统计](docs/probability.md#statistics) · [信息论与隐私](docs/probability.md#information) · [随机代数结构](docs/probability.md#random-algebra) |
| **机器学习** | [统计学习与泛化界](docs/learning.md#learning-theory) · [神经网络](docs/learning.md#networks) · [强化学习与控制](docs/learning.md#rl) |
| **优化与应用数学** | [凸优化与线性规划](docs/applied.md#optimization) · [平方和方法](docs/applied.md#sos) · [数值分析与科学计算](docs/applied.md#numerics) · [经济学与金融数学](docs/applied.md#economics) · [博弈论与社会选择](docs/applied.md#game-theory) · [工程建模](docs/applied.md#engineering) |
| **逻辑与数学基础** | [集合论与基数算术](docs/logic.md#sets) · [数理逻辑与模型论](docs/logic.md#formal-logic) · [不完备性与算术](docs/logic.md#incompleteness) · [模态逻辑与可证性](docs/logic.md#modal) · [类型论与 λ 演算](docs/logic.md#types) · [范畴论](docs/logic.md#categories) · [高阶范畴与同伦](docs/logic.md#higher) · [可计算性与程序逻辑](docs/logic.md#semantics) |
| **理论计算机科学** | [算法与数据结构](docs/computation.md#algorithms) · [计算复杂性与下界](docs/computation.md#complexity) · [自动机与形式语言](docs/computation.md#automata) · [密码学](docs/computation.md#crypto) · [证明系统与证书](docs/computation.md#proof-systems) · [分布式与并发系统](docs/computation.md#distributed) |
| **数学物理** | [量子力学与基础](docs/physics.md#quantum) · [量子信息与多体系统](docs/physics.md#quantum-information) · [量子计算与算法](docs/physics.md#quantum-computing) · [场论与规范理论](docs/physics.md#qft) · [经典力学与物理建模](docs/physics.md#mechanics) |
| **综合数学库与题集** | [综合数学库](docs/collections.md#libraries) · [论文与研究成果集](docs/collections.md#papers) · [埃尔德什问题](docs/collections.md#erdos) · [数学竞赛与奥赛](docs/collections.md#competitions) · [猜想与基准题集](docs/collections.md#benchmarks) |

## Lean MCP 工具

点击工具名打开项目，点击用途查看[配置说明和可调用的工具](docs/mcp.md)。

| 用途 | MCP 服务 |
| --- | --- |
| **[定理检索](docs/mcp.md#search)** | [dududuguo/lean-local-search-mcp](https://github.com/dududuguo/lean-local-search-mcp) · [lean-explore/lean-explore](https://github.com/lean-explore/lean-explore) · [BeaconLight-Research/beaconlight-math-mcp](https://github.com/BeaconLight-Research/beaconlight-math-mcp) · [CriticalLine/lean-mathlib-docs-mcp](https://github.com/CriticalLine/lean-mathlib-docs-mcp) · [StatLean/Stoogle](https://github.com/StatLean/Stoogle) · [magicknight/lean-pathfinder](https://github.com/magicknight/lean-pathfinder) · [Archerkattri/mathlas](https://github.com/Archerkattri/mathlas) |
| **[依赖分析](docs/mcp.md#dependencies)** | [optsuite/lean-tools-mcp](https://github.com/optsuite/lean-tools-mcp) · [iiis-lean/lean-mcp-toolkit](https://github.com/iiis-lean/lean-mcp-toolkit) · [Knuckles-Team/lean-mcp](https://github.com/Knuckles-Team/lean-mcp) |
| **[交互证明](docs/mcp.md#interactive)** | [oOo0oOo/lean-lsp-mcp](https://github.com/oOo0oOo/lean-lsp-mcp) · [leanprover/lean-beam](https://github.com/leanprover/lean-beam) · [epfl-lara/LeanProbe](https://github.com/epfl-lara/LeanProbe) · [jcreinhold/lean-host-mcp](https://github.com/jcreinhold/lean-host-mcp) · [r-irbe/lean4-lsp-mcp](https://github.com/r-irbe/lean4-lsp-mcp) · [RIvance/lean4-mcp](https://github.com/RIvance/lean4-mcp) · [richard-schmidt/LeanMCP](https://github.com/richard-schmidt/LeanMCP) |
| **[检查与自动化](docs/mcp.md#automation)** | [padieul/lean-proof-auto-mcp](https://github.com/padieul/lean-proof-auto-mcp) · [Linyxus/lean4check](https://github.com/Linyxus/lean4check) · [HyoAkira/lean-mcp](https://github.com/HyoAkira/lean-mcp) |
| **[笔记本与学习](docs/mcp.md#notebooks)** | [Verilean/xeus-lean](https://github.com/Verilean/xeus-lean) · [wxyshihxs/lean4-mcp](https://github.com/wxyshihxs/lean4-mcp) |
| **[证明任务](docs/mcp.md#remote)** | [AxiomMath/axle-mcp-server](https://github.com/AxiomMath/axle-mcp-server) · [Axiomatic-AI/ax-prover-base-mcp](https://github.com/Axiomatic-AI/ax-prover-base-mcp) · [sandraschi/leanforge-mcp](https://github.com/sandraschi/leanforge-mcp) |
| **[第三方适配器](docs/mcp.md#adapters)** | [gleachkr/aristotle-mcp](https://github.com/gleachkr/aristotle-mcp) · [septract/lean-aristotle-mcp](https://github.com/septract/lean-aristotle-mcp) |

## 团队

[Anthropic](docs/teams.md#anthropic) · [OpenAI](docs/teams.md#openai) · [Plasma AI](docs/teams.md#plasma-ai) · [Google DeepMind](docs/teams.md#google-deepmind) · [Axiom Math](docs/teams.md#axiom-math) · [Math Inc](docs/teams.md#math-inc) · [Project Numina](docs/teams.md#project-numina)
