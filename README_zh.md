<!-- Generated from highlights.json, topics.json and data/*.json with python code/awesome.py --readme -->
# Awesome Lean 4

[![MIT License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

**按[学科](#数学领域)浏览 Lean 4 数学库、基准题集和形式化证明。** 每个条目都附有源码快照和 Lean 版本。可[按关键词或版本检索](docs/usage.md#catalog)，也可查看[引理调用示例](docs/examples.md)。

**501** 个项目 · **482** 个仓库 · **85** 个研究方向 · **139** 个声明链接 · **26** 个调用示例 · **27** 个 Lean MCP 服务

一个仓库可以包含多个 Lean 项目。[目录](catalog.json)按项目根目录计数，同一项目跨学科收录时只计一次。

[English](README.md) · [Lean MCP 工具](#lean-mcp-工具) · [按团队查找](docs/teams.md) · [使用说明](docs/usage.md) · [更新日志](CHANGELOG.md)（[RSS 订阅](https://raw.githubusercontent.com/dududuguo/Awesome-lean4/main/feed.xml)） · [提交你的仓库](CONTRIBUTING.md)

## 2026-12-20 新增的 17 个仓库

- **[1 个库与自动化工具](docs/collections.md#libraries)** · [leansqlite](https://github.com/leanprover/leansqlite/tree/c492dde5ad4e572c638b8c752d7413d9c73253c1)

<details>
<summary>按学科查看 16 个研究项目</summary>

| 学科 | 研究项目 |
| --- | --- |
| [数论](docs/number-theory.md) | [黎曼猜想与狄利克雷 GRH：Alpöge Lean 开发的精简版](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh) · [Alpöge、匿名合作者与 Claude 证明的去混淆可读版](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/tree/8e2ccc599a3c57fd94fcc6dfe50b3b353cc9c50a) · [对模一致的算术级数素数分布（GRH）](https://github.com/anotb/grh-bridge-lean/tree/ab0e8163e21bc233c03754a61094256d8d1bb962) · [狄利克雷 L 函数的 Lindelöf 猜想（GRH）](https://github.com/markprizmic1-source/lindelof-grh-lean/tree/d8f3b6f06e7462ff68f4ef4a4bb251174a681e3c) · [任意阶 Chowla 相关（GRH）](https://github.com/Vlado-V/ordinary-chowla/tree/eb022d3b81880c295389e55757edebb56e03eb8d) · [切比雪夫偏差（以 GRH 为输入公理）](https://github.com/ToukoUrsin/chebyshev-bias/tree/f3995eb837e1779b263407de8be5465353ffbbce) · [GRH 下的特征和（输入公理）](https://github.com/ToukoUrsin/montgomery-vaughan/tree/c348fdfd088dea0dd1ca62eeeba4045d86dc668b) · [(ℤ/qℤ)* 上的素数扩展图（以 GRH 为输入公理）](https://github.com/ToukoUrsin/jmv-expander/tree/23028dbd0f10ace67591a46f9650e7d609a9fd0e) · [Maass 形式的一级密度](https://github.com/pachterlab/maass-density/tree/f02e1af5424a3e35efa02113d1f0b622aae70f68) |
| [代数与代数几何](docs/algebra.md) | [Alpöge 的雅可比猜想反例](https://github.com/alerad/alpoge-lean/tree/b8eec94711a9b73151929b78cbd7cb999a008590) · [任意域上的雅可比猜想反例](https://github.com/deancureton/jacobian/tree/0d4a9212d874226ad81ce5a926becddfa94e6a88) |
| [分析与偏微分方程](docs/analysis.md) | [无外力 Navier–Stokes 爆破（Alpöge 与 Buckmaster）](https://github.com/tristanbuckmaster/navier-stokes/tree/ad53419de079eb8f95f60313473374624a348546/lean) |
| [几何与拓扑](docs/geometry.md) | [怪 4 维球（声称）](https://github.com/manolesc/ExoticFourSphere/tree/5845c7a2c1838138f1b73a862cb7225736977f77) |
| [综合数学库与题集](docs/collections.md) | [Erdős 问题 #782 (ii)](https://github.com/max-otc/crx-erdos-782/tree/5963ea671c48632623a740ffb9e18551007b6729) · [Erdős 问题 #885](https://github.com/max-otc/crx-erdos-885/tree/ca54c7ea50fbadb27f6ada2d808367d736ee0b03) · [到 Formal Conjectures 的桥接](https://github.com/TWildberger/alpoge-fc-bridges/tree/9f3f637c26b9da9335105cc31890b44a1bc124fe) |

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
