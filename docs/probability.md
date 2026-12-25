<!-- Generated from topics.json and data/*.json with python code/awesome.py --readme -->
<a name="overview"></a>

# Probability and statistics · 概率与统计

[All subjects](../README.md) · [中文目录](../README_zh.md) · [By team](teams.md) · [使用说明 / Guide](usage.md)

[Submit a project / 提交项目](../CONTRIBUTING.md) · [data/probability.json](../data/probability.json)

- [Probability foundations · 概率论基础](#foundations) (8)
- [Concentration inequalities · 集中不等式](#concentration) (4)
- [Random matrices · 随机矩阵](#random-matrices) (4)
- [Stochastic processes and calculus · 随机过程与随机分析](#processes) (11)
- [Random walks and Markov chains · 随机游走与马尔可夫链](#markov) (7)
- [Limit theorems and extremes · 极限定理与极值理论](#limits) (6)
- [Statistics and inference · 统计推断与高维统计](#statistics) (14)
- [Information theory and privacy · 信息论与隐私](#information) (10)
- [Random algebraic structures · 随机代数结构](#random-algebra) (1)

<a name="foundations"></a>

## Probability foundations · 概率论基础

- [Copulas, dependence and rank correlation](https://github.com/Corrram/copula/tree/fe53ea2f3e6af41da8541e7d0aa2edc38ed0dcc8) · `Corrram/copula` · [Lean 4.34.0](https://github.com/Corrram/copula/blob/fe53ea2f3e6af41da8541e7d0aa2edc38ed0dcc8/lean-toolchain)
- [Exchangeability and de Finetti’s theorem](https://github.com/cameronfreer/exchangeability/tree/e0532e59ceff23edab44dda9ab0655debbc9cc22) · `cameronfreer/exchangeability` · [Lean 4.30.0](https://github.com/cameronfreer/exchangeability/blob/e0532e59ceff23edab44dda9ab0655debbc9cc22/lean-toolchain)
- [Kolmogorov extension theorem](https://github.com/RemyDegenne/kolmogorov_extension4/tree/159dbd754decb32fd4b0f87420b03d5d965bc647) · `RemyDegenne/kolmogorov_extension4` · [Lean 4.35.0](https://github.com/RemyDegenne/kolmogorov_extension4/blob/159dbd754decb32fd4b0f87420b03d5d965bc647/lean-toolchain)
- [Quasi-Borel spaces](https://github.com/YellPika/quasi-borel-spaces/tree/f8c77bcb9db5975c1aa74d49c364ec289c91d79b) · `YellPika/quasi-borel-spaces` · [Lean 4.28.0-rc1](https://github.com/YellPika/quasi-borel-spaces/blob/f8c77bcb9db5975c1aa74d49c364ec289c91d79b/lean-toolchain)
- [Birkhoff pointwise ergodic theorem](https://github.com/lua-vr/pointwise-birkhoff/tree/fc06094ca0506d8d74eba8b45b34882ce5930bf4) · `lua-vr/pointwise-birkhoff` · [Lean 4.20.0-rc5](https://github.com/lua-vr/pointwise-birkhoff/blob/fc06094ca0506d8d74eba8b45b34882ce5930bf4/lean-toolchain)
- [Bochner and Minlos theorems](https://github.com/mrdouglasny/bochner/tree/58405ecd328cf8383a1c0b53d37605fe61a0b3f6) · `mrdouglasny/bochner` · [Lean 4.33.0-rc1](https://github.com/mrdouglasny/bochner/blob/58405ecd328cf8383a1c0b53d37605fe61a0b3f6/lean-toolchain)
- [Probability, statistics and learning theory](https://github.com/Lean-MoDS/StatsMLlib/tree/edcd3104f1eaf6b2eba9d2fc7ecb0f09aa7f606f) · `Lean-MoDS/StatsMLlib` · [Lean 4.35.0](https://github.com/Lean-MoDS/StatsMLlib/blob/edcd3104f1eaf6b2eba9d2fc7ecb0f09aa7f606f/lean-toolchain)
- [Stochastic debate](https://github.com/google-deepmind/debate/tree/de3a6e500ae1a65dfeea2f91ef519ebad9704be0) · `google-deepmind/debate` · [Lean 4.8.0](https://github.com/google-deepmind/debate/blob/de3a6e500ae1a65dfeea2f91ef519ebad9704be0/lean-toolchain)

[↑ Top](#overview)

<a name="concentration"></a>

## Concentration inequalities · 集中不等式

- [High-dimensional probability, concentration and random matrices](https://github.com/dududuguo/HighDimProb/tree/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae) · `dududuguo/HighDimProb` · [Lean 4.29.1](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/lean-toolchain)
  - [Hoeffding’s inequality](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L654) ([Use / 用法](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProbJudge/Concentration/HoeffdingUse.lean#L24)) · [Independence after centering](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L41) ([Use / 用法](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L696)) · [Bounded to sub-Gaussian MGF](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L316) ([Use / 用法](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L380)) · [Bernstein’s inequality](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Bernstein.lean#L858) ([Use / 用法](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProbJudge/Concentration/BernsteinUse.lean#L26))
- [Rademacher complexity and generalization bounds](https://github.com/auto-res/lean-rademacher/tree/db9f18714b0b9934553c37db1b41250462dc7faa) · `auto-res/lean-rademacher` · [Lean 4.32.0](https://github.com/auto-res/lean-rademacher/blob/db9f18714b0b9934553c37db1b41250462dc7faa/lean-toolchain)
- [Statistical learning and empirical Bernstein inequalities](https://github.com/Robby955/FormalSLT/tree/6299afae8cbb86e97f5a2e852834907fe86afdb7) · `Robby955/FormalSLT` · [Lean 4.32.2](https://github.com/Robby955/FormalSLT/blob/6299afae8cbb86e97f5a2e852834907fe86afdb7/lean-toolchain)
- [Statistical learning theory · empirical processes and minimax rates](https://github.com/YuanheZ/lean-stat-learning-theory/tree/d0f506f0a695018265dccb33bcb05e2f5ca1c876) · `YuanheZ/lean-stat-learning-theory` · [Lean 4.32.0](https://github.com/YuanheZ/lean-stat-learning-theory/blob/d0f506f0a695018265dccb33bcb05e2f5ca1c876/lean-toolchain)

[↑ Top](#overview)

<a name="random-matrices"></a>

## Random matrices · 随机矩阵

- [Band matrices and quantum unique ergodicity](https://github.com/AxiomMath/BandMatrixQUE/tree/ad59520033d1ed202d582b256232d5ead86fa735) · `AxiomMath/BandMatrixQUE` · [Lean 4.35.0-rc3](https://github.com/AxiomMath/BandMatrixQUE/blob/ad59520033d1ed202d582b256232d5ead86fa735/lean-toolchain)
- [Wigner semicircle law](https://github.com/FredRaj3/SemicircleLaw/tree/7c9eb0dac7de5ff00add687a82a250e39bc89eea) · `FredRaj3/SemicircleLaw` · [Lean 4.28.0](https://github.com/FredRaj3/SemicircleLaw/blob/7c9eb0dac7de5ff00add687a82a250e39bc89eea/lean-toolchain)
- [High-dimensional probability, concentration and random matrices](https://github.com/dududuguo/HighDimProb/tree/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae) · `dududuguo/HighDimProb` · [Lean 4.29.1](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/lean-toolchain)
- [Principal component error in high-dimensional factor models](https://github.com/AxiomMath/PrincipalComponentError/tree/ac419e26b93ef95e3ef9826f29344540be25f6a5) · `AxiomMath/PrincipalComponentError` · [Lean 4.35.0-rc2](https://github.com/AxiomMath/PrincipalComponentError/blob/ac419e26b93ef95e3ef9826f29344540be25f6a5/lean-toolchain)

[↑ Top](#overview)

<a name="processes"></a>

## Stochastic processes and calculus · 随机过程与随机分析

- [Brownian motion](https://github.com/RemyDegenne/brownian-motion/tree/8fd8dc52830cdd07cf9cc8eadd533e284425fa6f) · `RemyDegenne/brownian-motion` · [Lean 4.36.0-rc2](https://github.com/RemyDegenne/brownian-motion/blob/8fd8dc52830cdd07cf9cc8eadd533e284425fa6f/lean-toolchain)
- [Gaussian fields](https://github.com/mrdouglasny/gaussian-field/tree/1283a2721377a36e80672799fcc1f69a494c8ea0) · `mrdouglasny/gaussian-field` · [Lean 4.33.0-rc1](https://github.com/mrdouglasny/gaussian-field/blob/1283a2721377a36e80672799fcc1f69a494c8ea0/lean-toolchain)
- [Gibbs measures](https://github.com/YaelDillies/gibbs-measure/tree/8543dfaa222304a9e7f33601a587ccb46da225bc) · `YaelDillies/gibbs-measure` · [Lean 4.37.0-rc1](https://github.com/YaelDillies/gibbs-measure/blob/8543dfaa222304a9e7f33601a587ccb46da225bc/lean-toolchain)
- [Lévy stochastic calculus](https://github.com/cgarryZA/LevyStochCalc/tree/9a9d949727b62f9c5cbe8d4c858f93ad634fd3c7) · `cgarryZA/LevyStochCalc` · [Lean 4.32.0](https://github.com/cgarryZA/LevyStochCalc/blob/9a9d949727b62f9c5cbe8d4c858f93ad634fd3c7/lean-toolchain)
- [Stochastic hybrid systems](https://github.com/cavargar/SHSLib/tree/427287d7ba47031331cc5842e5aaf3db1b5a2417) · `cavargar/SHSLib` · [Lean 4.28.0](https://github.com/cavargar/SHSLib/blob/427287d7ba47031331cc5842e5aaf3db1b5a2417/lean-toolchain)
- [Walsh stochastic integration against space-time white noise](https://github.com/chenle02/walsh-integral-lean/tree/f157a015736c858563144d58cfa4b05abd347d98) · `chenle02/walsh-integral-lean` · [Lean 4.35.0](https://github.com/chenle02/walsh-integral-lean/blob/f157a015736c858563144d58cfa4b05abd347d98/lean-toolchain)
  - [Mean zero of the Walsh integral for predictable L² integrands](https://github.com/chenle02/walsh-integral-lean/blob/f157a015736c858563144d58cfa4b05abd347d98/WalshIntegral/Integral.lean#L804) ([Use / 用法](https://github.com/chenle02/walsh-integral-lean/blob/f157a015736c858563144d58cfa4b05abd347d98/WalshIntegral/Integral.lean#L823))
- [Coarse-graining and stochastic homogenization of elliptic equations](https://github.com/scottnarmstrong/CoarseGraining/tree/310d1a6bab3ba2d398cdaffec32f3c9d4b5a24be) · `scottnarmstrong/CoarseGraining` · [Lean 4.35.0-rc2](https://github.com/scottnarmstrong/CoarseGraining/blob/310d1a6bab3ba2d398cdaffec32f3c9d4b5a24be/lean-toolchain)
- [Financial mathematics](https://github.com/formal-applied-math/formal-mathfin/tree/7932a03ef3c9e28446becdf7880b128a779e1891) · `formal-applied-math/formal-mathfin` · [Lean 4.36.0](https://github.com/formal-applied-math/formal-mathfin/blob/7932a03ef3c9e28446becdf7880b128a779e1891/lean-toolchain)
- [Gaussian free fields and Osterwalder–Schrader axioms](https://github.com/mrdouglasny/OSforGFF/tree/fef84a82937dfd2bb7f672108a72da329d3ef0fd) · `mrdouglasny/OSforGFF` · [Lean 4.33.0-rc1](https://github.com/mrdouglasny/OSforGFF/blob/fef84a82937dfd2bb7f672108a72da329d3ef0fd/lean-toolchain)
- [High-dimensional probability, concentration and random matrices](https://github.com/dududuguo/HighDimProb/tree/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae) · `dududuguo/HighDimProb` · [Lean 4.29.1](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/lean-toolchain)
  - [Independence after centering](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L41) ([Use / 用法](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L696))
- [Markov semigroups and functional inequalities](https://github.com/mrdouglasny/markov-semigroups/tree/0b5dd80ad918f7e8ab23bb2fac5eb9c7d373a795) · `mrdouglasny/markov-semigroups` · [Lean 4.30.0](https://github.com/mrdouglasny/markov-semigroups/blob/0b5dd80ad918f7e8ab23bb2fac5eb9c7d373a795/lean-toolchain)

[↑ Top](#overview)

<a name="markov"></a>

## Random walks and Markov chains · 随机游走与马尔可夫链

- [Adjacent transposition shuffle on a cycle](https://github.com/AxiomMath/CycleCutoff/tree/4e849131d4de455192aaae9ef510b90a1e81fb2b) · `AxiomMath/CycleCutoff` · [Lean 4.36.0](https://github.com/AxiomMath/CycleCutoff/blob/4e849131d4de455192aaae9ef510b90a1e81fb2b/lean-toolchain)
- [Even-exponent dihedral monotonicity](https://github.com/AxiomMath/EvenExponentDihedralMonotonicity/tree/0e8be7a5defa372f2d223007b281f676a87302b8) · `AxiomMath/EvenExponentDihedralMonotonicity` · [Lean 4.33.0](https://github.com/AxiomMath/EvenExponentDihedralMonotonicity/blob/0e8be7a5defa372f2d223007b281f676a87302b8/lean-toolchain)
- [Lyons–White conjecture](https://github.com/AxiomMath/LyonsWhite/tree/56f3f0fddc05a94556d580f0f4a9be78f75b7e7e) · `AxiomMath/LyonsWhite` · [Lean 4.36.0](https://github.com/AxiomMath/LyonsWhite/blob/56f3f0fddc05a94556d580f0f4a9be78f75b7e7e/lean-toolchain)
- [Markov chain Monte Carlo](https://github.com/or4nge19/MCMC/tree/5a93c41b1842d8a48adb78575370f893b6cf3894) · `or4nge19/MCMC` · [Lean 4.29.0](https://github.com/or4nge19/MCMC/blob/5a93c41b1842d8a48adb78575370f893b6cf3894/lean-toolchain)
- [Markov semigroups and functional inequalities](https://github.com/mrdouglasny/markov-semigroups/tree/0b5dd80ad918f7e8ab23bb2fac5eb9c7d373a795) · `mrdouglasny/markov-semigroups` · [Lean 4.30.0](https://github.com/mrdouglasny/markov-semigroups/blob/0b5dd80ad918f7e8ab23bb2fac5eb9c7d373a795/lean-toolchain)
- [Markov decision processes](https://github.com/formalproofs/MDPLib/tree/161f4dbd14caa22bec2e30a421a94acddcb996d5) · `formalproofs/MDPLib` · [Lean 4.34.0-rc2](https://github.com/formalproofs/MDPLib/blob/161f4dbd14caa22bec2e30a421a94acddcb996d5/lean-toolchain)
- [Reinforcement learning theory](https://github.com/ShangtongZhang/rl-theory-in-lean/tree/fec0b5d1a03e90479945286532f89e4f22cfcd1e) · `ShangtongZhang/rl-theory-in-lean` · [Lean 4.22.0-rc3](https://github.com/ShangtongZhang/rl-theory-in-lean/blob/fec0b5d1a03e90479945286532f89e4f22cfcd1e/lean-toolchain)

[↑ Top](#overview)

<a name="limits"></a>

## Limit theorems and extremes · 极限定理与极值理论

- [Berry–Esseen and Bentkus bounds](https://github.com/Polarnova/ProbabilityApproximation/tree/a2fc5bda874d9b69186c0ba165bf79f3b9897662) · `Polarnova/ProbabilityApproximation` · [Lean 4.32.0](https://github.com/Polarnova/ProbabilityApproximation/blob/a2fc5bda874d9b69186c0ba165bf79f3b9897662/lean-toolchain)
- [Central limit theorem](https://github.com/RemyDegenne/CLT/tree/760df08d054dc406fb2d88d4c8d186034f9ba852) · `RemyDegenne/CLT` · [Lean 4.29.0-rc3](https://github.com/RemyDegenne/CLT/blob/760df08d054dc406fb2d88d4c8d186034f9ba852/lean-toolchain)
- [Extreme value theory](https://github.com/kkytola/ExtremeValueProject/tree/f7c9a8ce260d5cd526bb7f868010dee5afa7f746) · `kkytola/ExtremeValueProject` · [Lean 4.32.0-rc1](https://github.com/kkytola/ExtremeValueProject/blob/f7c9a8ce260d5cd526bb7f868010dee5afa7f746/lean-toolchain)
- [Erdős–Kac local law for growing shifts on fixed progressions](https://github.com/OurGoldbachProofs/moving-shift-erdos-kac/tree/c99013de01bcbc71c50cd0771b0efd7ab7b595d3) · `OurGoldbachProofs/moving-shift-erdos-kac` · [Lean 4.36.0](https://github.com/OurGoldbachProofs/moving-shift-erdos-kac/blob/c99013de01bcbc71c50cd0771b0efd7ab7b595d3/lean-toolchain)
- [Hildebrand’s conjecture · consecutive divisor-count ratios at all large scales](https://github.com/Goldbach-Proofs/two-point-local-limit-notes/tree/da4a4ce6d9eb74be5c6d1ab08d2b23403bc42d86) · `Goldbach-Proofs/two-point-local-limit-notes` · [Lean 4.36.0](https://github.com/Goldbach-Proofs/two-point-local-limit-notes/blob/da4a4ce6d9eb74be5c6d1ab08d2b23403bc42d86/lean-toolchain)
- [Wigner semicircle law](https://github.com/FredRaj3/SemicircleLaw/tree/7c9eb0dac7de5ff00add687a82a250e39bc89eea) · `FredRaj3/SemicircleLaw` · [Lean 4.28.0](https://github.com/FredRaj3/SemicircleLaw/blob/7c9eb0dac7de5ff00add687a82a250e39bc89eea/lean-toolchain)

[↑ Top](#overview)

<a name="statistics"></a>

## Statistics and inference · 统计推断与高维统计

- [Estimation error in latent factor models](https://github.com/AxiomMath/LatentError/tree/7996b27ac9fc7d18a9899c947ce056c98e778101) · `AxiomMath/LatentError` · [Lean 4.28.0](https://github.com/AxiomMath/LatentError/blob/7996b27ac9fc7d18a9899c947ce056c98e778101/lean-toolchain)
- [Principal component error in high-dimensional factor models](https://github.com/AxiomMath/PrincipalComponentError/tree/ac419e26b93ef95e3ef9826f29344540be25f6a5) · `AxiomMath/PrincipalComponentError` · [Lean 4.35.0-rc2](https://github.com/AxiomMath/PrincipalComponentError/blob/ac419e26b93ef95e3ef9826f29344540be25f6a5/lean-toolchain)
- [Statistical theory](https://github.com/StatLean/Stat-Lean/tree/b972a0814e305fc132179660e3b2f9f1bfaf5b92) · `StatLean/Stat-Lean` · [Lean 4.35.0](https://github.com/StatLean/Stat-Lean/blob/b972a0814e305fc132179660e3b2f9f1bfaf5b92/lean-toolchain)
- [Statistics library](https://github.com/stat-lib/statlib/tree/8c95743db43600d829d675bf3f8675be65e1ef10) · `stat-lib/statlib` · [Lean 4.37.0-rc1](https://github.com/stat-lib/statlib/blob/8c95743db43600d829d675bf3f8675be65e1ef10/lean-toolchain)
- [Berry–Esseen and Bentkus bounds](https://github.com/Polarnova/ProbabilityApproximation/tree/a2fc5bda874d9b69186c0ba165bf79f3b9897662) · `Polarnova/ProbabilityApproximation` · [Lean 4.32.0](https://github.com/Polarnova/ProbabilityApproximation/blob/a2fc5bda874d9b69186c0ba165bf79f3b9897662/lean-toolchain)
- [Copulas, dependence and rank correlation](https://github.com/Corrram/copula/tree/fe53ea2f3e6af41da8541e7d0aa2edc38ed0dcc8) · `Corrram/copula` · [Lean 4.34.0](https://github.com/Corrram/copula/blob/fe53ea2f3e6af41da8541e7d0aa2edc38ed0dcc8/lean-toolchain)
- [Differential privacy](https://github.com/leanprover/SampCert/tree/a2c53bb5ff790e729e252958060699b7eff898b9) · `leanprover/SampCert` · [Lean 4.34.1](https://github.com/leanprover/SampCert/blob/a2c53bb5ff790e729e252958060699b7eff898b9/lean-toolchain)
- [Exchangeability and de Finetti’s theorem](https://github.com/cameronfreer/exchangeability/tree/e0532e59ceff23edab44dda9ab0655debbc9cc22) · `cameronfreer/exchangeability` · [Lean 4.30.0](https://github.com/cameronfreer/exchangeability/blob/e0532e59ceff23edab44dda9ab0655debbc9cc22/lean-toolchain)
- [Extreme value theory](https://github.com/kkytola/ExtremeValueProject/tree/f7c9a8ce260d5cd526bb7f868010dee5afa7f746) · `kkytola/ExtremeValueProject` · [Lean 4.32.0-rc1](https://github.com/kkytola/ExtremeValueProject/blob/f7c9a8ce260d5cd526bb7f868010dee5afa7f746/lean-toolchain)
- [Markov chain Monte Carlo](https://github.com/or4nge19/MCMC/tree/5a93c41b1842d8a48adb78575370f893b6cf3894) · `or4nge19/MCMC` · [Lean 4.29.0](https://github.com/or4nge19/MCMC/blob/5a93c41b1842d8a48adb78575370f893b6cf3894/lean-toolchain)
- [Probability, statistics and learning theory](https://github.com/Lean-MoDS/StatsMLlib/tree/edcd3104f1eaf6b2eba9d2fc7ecb0f09aa7f606f) · `Lean-MoDS/StatsMLlib` · [Lean 4.35.0](https://github.com/Lean-MoDS/StatsMLlib/blob/edcd3104f1eaf6b2eba9d2fc7ecb0f09aa7f606f/lean-toolchain)
- [Statistical learning and empirical Bernstein inequalities](https://github.com/Robby955/FormalSLT/tree/6299afae8cbb86e97f5a2e852834907fe86afdb7) · `Robby955/FormalSLT` · [Lean 4.32.2](https://github.com/Robby955/FormalSLT/blob/6299afae8cbb86e97f5a2e852834907fe86afdb7/lean-toolchain)
- [Statistical learning theory · empirical processes and minimax rates](https://github.com/YuanheZ/lean-stat-learning-theory/tree/d0f506f0a695018265dccb33bcb05e2f5ca1c876) · `YuanheZ/lean-stat-learning-theory` · [Lean 4.32.0](https://github.com/YuanheZ/lean-stat-learning-theory/blob/d0f506f0a695018265dccb33bcb05e2f5ca1c876/lean-toolchain)
- [Testing lower bounds and information theory](https://github.com/RemyDegenne/testing-lower-bounds/tree/6c303c98977be5a81e5a659823d83038d48a9a04) · `RemyDegenne/testing-lower-bounds` · [Lean 4.35.0](https://github.com/RemyDegenne/testing-lower-bounds/blob/6c303c98977be5a81e5a659823d83038d48a9a04/lean-toolchain)

[↑ Top](#overview)

<a name="information"></a>

## Information theory and privacy · 信息论与隐私

- [Differential privacy](https://github.com/leanprover/SampCert/tree/a2c53bb5ff790e729e252958060699b7eff898b9) · `leanprover/SampCert` · [Lean 4.34.1](https://github.com/leanprover/SampCert/blob/a2c53bb5ff790e729e252958060699b7eff898b9/lean-toolchain)
- [Shannon entropy and information theory](https://github.com/SamuelSchlesinger/shannon-1948-formalization/tree/6886b919961342376d2d427704eaa6b8a104241e) · `SamuelSchlesinger/shannon-1948-formalization` · [Lean 4.28.0](https://github.com/SamuelSchlesinger/shannon-1948-formalization/blob/6886b919961342376d2d427704eaa6b8a104241e/lean-toolchain)
- [Testing lower bounds and information theory](https://github.com/RemyDegenne/testing-lower-bounds/tree/6c303c98977be5a81e5a659823d83038d48a9a04) · `RemyDegenne/testing-lower-bounds` · [Lean 4.35.0](https://github.com/RemyDegenne/testing-lower-bounds/blob/6c303c98977be5a81e5a659823d83038d48a9a04/lean-toolchain)
- [Communication complexity](https://github.com/morganfshirley/CommComp/tree/16cd688070e0af6b4bcce8d78ec85df94b3fbc7d) · `morganfshirley/CommComp` · [Lean 4.12.0-rc1](https://github.com/morganfshirley/CommComp/blob/16cd688070e0af6b4bcce8d78ec85df94b3fbc7d/lean-toolchain)
- [Huffman coding and optimality](https://github.com/AnirudhG07/LeanHuffmanCoding/tree/82acb4cfbe7deffbba3c110b188286a527429b63) · `AnirudhG07/LeanHuffmanCoding` · [Lean 4.31.0](https://github.com/AnirudhG07/LeanHuffmanCoding/blob/82acb4cfbe7deffbba3c110b188286a527429b63/lean-toolchain)
- [Kolmogorov complexity and algorithmic information](https://github.com/AlexeyMilovanov/kolmogorov-complexity-lean/tree/fceb9439545a6af74f6a178cae26bb8e0a9a36b9) · `AlexeyMilovanov/kolmogorov-complexity-lean` · [Lean 4.36.0](https://github.com/AlexeyMilovanov/kolmogorov-complexity-lean/blob/fceb9439545a6af74f6a178cae26bb8e0a9a36b9/lean-toolchain)
- [Polynomial Freiman–Ruzsa and entropy](https://github.com/teorth/pfr/tree/33488bffbe72da5f8939701e89d1ccc0d6954ce6) · `teorth/pfr` · [Lean 4.37.0-rc1](https://github.com/teorth/pfr/blob/33488bffbe72da5f8939701e89d1ccc0d6954ce6/lean-toolchain)
  - [Entropic Ruzsa triangle inequality](https://github.com/teorth/pfr/blob/33488bffbe72da5f8939701e89d1ccc0d6954ce6/PFR/ForMathlib/Entropy/RuzsaDist.lean#L443)
- [Quantum information theory](https://github.com/Timeroot/Lean-QuantumInfo/tree/94d3fdd8458f2b63c6893d66b1dc62ee12263044) · `Timeroot/Lean-QuantumInfo` · [Lean 4.33.0](https://github.com/Timeroot/Lean-QuantumInfo/blob/94d3fdd8458f2b63c6893d66b1dc62ee12263044/lean-toolchain)
- [Quantum information theory · channels, coding and higher-order maps](https://github.com/QuAIR/Lean-QIT/tree/8a931d4bda61ba503cfc0728704cfef5dedf2cff) · `QuAIR/Lean-QIT` · [Lean 4.34.0](https://github.com/QuAIR/Lean-QIT/blob/8a931d4bda61ba503cfc0728704cfef5dedf2cff/lean-toolchain)
- [Symmetric q-stability for balanced functions on the discrete cube · 1/2 ≤ q ≤ 9](https://github.com/google-research/symmetric-q-stability-lean/tree/d891d0d792fccc54fb9d4cd7a61ac6756678141d) · `google-research/symmetric-q-stability-lean` · [Lean 4.33.1](https://github.com/google-research/symmetric-q-stability-lean/blob/d891d0d792fccc54fb9d4cd7a61ac6756678141d/lean-toolchain)

[↑ Top](#overview)

<a name="random-algebra"></a>

## Random algebraic structures · 随机代数结构

- [Random hypersurfaces with sign coefficients](https://github.com/AxiomMath/BrowningSawin/tree/4cb2adf9f573b55446a7f9c27a400b2e3fe574ac) · `AxiomMath/BrowningSawin` · [Lean 4.36.0](https://github.com/AxiomMath/BrowningSawin/blob/4cb2adf9f573b55446a7f9c27a400b2e3fe574ac/lean-toolchain)

[↑ Top](#overview)
