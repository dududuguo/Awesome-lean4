<!-- Generated from topics.json and data/*.json with python code/awesome.py --readme -->
# Reuse examples · 按用途找引理

[All subjects](../README.md) · [中文目录](../README_zh.md) · [搜索更多引理](usage.md#lemmas)

Select a Lean name to read its statement. **See use** opens a proof that calls it at the same commit.

点声明名看需要满足的假设，点**看用法**看其他证明怎样传参或改写目标。

[Number theory / 数论](#number-theory) · [Algebra and algebraic geometry / 代数与代数几何](#algebra) · [Analysis and PDEs / 分析与偏微分方程](#analysis) · [Combinatorics and graphs / 组合与图论](#combinatorics) · [Geometry and topology / 几何与拓扑](#geometry) · [Probability and statistics / 概率与统计](#probability) · [Machine learning / 机器学习](#learning)

<a name="number-theory"></a>

## Number theory · 数论

- **Apply Beal’s conjecture with equal exponents to prove Fermat’s last theorem** · 令三个指数相等，用比尔猜想证明费马大定理
  - [`BealConjecture.beal_conjecture`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/Beal/GCD.lean#L38) · [See use / 看用法](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/Beal/FermatLastTheorem.lean#L36) · [math](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI) · [Lean 4.34.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/lean-toolchain)
- **Combine an Ackermann bound with the other bounds for cosets** · 将阿克曼界与其他界合并，得到陪集上的有效法尔廷斯定理
  - [`w601852.w314313`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/EffectiveFaltingsCosetsProved.lean#L208) · [See use / 看用法](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/EffectiveFaltingsCosetsProved.lean#L215) · [alpoge-dec14 / project-05](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05) · [Lean 4.34.1](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/lean-toolchain)
- **Combine four families of exponent exclusions to prove Beal’s conjecture** · 合并四类指数的排除结果，推出比尔猜想
  - [`OAI.NumberTheory.Beal.conjecture_of_signature_families`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/Beal/Signatures.lean#L56) · [See use / 看用法](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/Beal/Main.lean#L40) · [math](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI) · [Lean 4.34.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/lean-toolchain)
- **Convert a common prime divisor into a lower bound on the gcd** · 用公共素因子证明三个底数的最大公约数大于 1
  - [`OAI.NumberTheory.Beal.conjecture`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/Beal/Main.lean#L31) · [See use / 看用法](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/Beal/GCD.lean#L40) · [math](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI) · [Lean 4.34.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/lean-toolchain)
- **Derive the joint statement from effective Mordell** · 用有效莫德尔定理推出联合命题
  - [`w739354.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/EffectiveMordellProved.lean#L20) · [See use / 看用法](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/EffectiveMordellProved.lean#L23) · [alpoge-dec14 / project-03](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03) · [Lean 4.34.1](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/lean-toolchain)
- **Factor an element into a uniformizer power and a unit** · 把非零元分解为一致化元的幂与单位的乘积
  - [`IsDedekindDomain.HeightOneSpectrum.adicCompletion.eq_pow_uniformizer_mul_unit`](https://github.com/ImperialCollegeLondon/FLT/blob/d8c19373a2800e8c658e5a8aa59d87f565ef30c7/FLT/DedekindDomain/AdicValuation.lean#L498) · [See use / 看用法](https://github.com/ImperialCollegeLondon/FLT/blob/d8c19373a2800e8c658e5a8aa59d87f565ef30c7/FLT/DedekindDomain/AdicValuation.lean#L525) · [Imperial FLT](https://github.com/ImperialCollegeLondon/FLT/tree/d8c19373a2800e8c658e5a8aa59d87f565ef30c7) · [Lean 4.36.0](https://github.com/ImperialCollegeLondon/FLT/blob/d8c19373a2800e8c658e5a8aa59d87f565ef30c7/lean-toolchain)
- **Specialize a statement about Dirichlet L-function zeros to primitive characters** · 将狄利克雷 L 函数零点的结论用于本原特征
  - [`LFunction_eq_zero_re`](https://github.com/leanprover-community/riemann-hypothesis/blob/5b1449801724868df8f2f0d652a040ebc48421c8/src/Main.lean#L21) · [See use / 看用法](https://github.com/leanprover-community/riemann-hypothesis/blob/5b1449801724868df8f2f0d652a040ebc48421c8/src/Main.lean#L26) · [riemann-hypothesis](https://github.com/leanprover-community/riemann-hypothesis/tree/5b1449801724868df8f2f0d652a040ebc48421c8) · [Lean 4.37.0-rc1](https://github.com/leanprover-community/riemann-hypothesis/blob/5b1449801724868df8f2f0d652a040ebc48421c8/lean-toolchain)
- **Use a zero-free region to prove holomorphy of the logarithmic derivative** · 用无零区域证明对数导数全纯
  - [`ZetaZeroFree1`](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/StrongPNT.lean#L2885) · [See use / 看用法](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/StrongPNT.lean#L2903) · [PrimeNumberTheoremAnd](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/tree/471f10c8164d59ed782680c5cd5d884e632e43c9) · [Lean 4.36.0](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/lean-toolchain)

<a name="algebra"></a>

## Algebra and algebraic geometry · 代数与代数几何

- **Combine the rational case with the integer case of Fueter–Pólya** · 将有理数情形与整数情形合并，得到 Fueter–Pólya 的完整命题
  - [`w484705.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/FueterPolyaConjectureProvedB.lean#L198) · [See use / 看用法](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/FueterPolyaConjectureProvedB.lean#L202) · [alpoge-dec14 / project-05](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05) · [Lean 4.34.1](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/lean-toolchain)

<a name="analysis"></a>

## Analysis and PDEs · 分析与偏微分方程

- **Bound a supremum using a single-term Brascamp–Lieb estimate** · 用逐项估计控制 Brascamp–Lieb 常数的上确界
  - [`BrascampLieb.upperBound_single_term`](https://github.com/project-numina/BrascampLieb/blob/413f2bfd31100187eb6c2d632c9cbf12e3115494/BrascampLieb/Code/MainTheorems.lean#L9) · [See use / 看用法](https://github.com/project-numina/BrascampLieb/blob/413f2bfd31100187eb6c2d632c9cbf12e3115494/BrascampLieb/Code/MainTheorems.lean#L157) · [BrascampLieb](https://github.com/project-numina/BrascampLieb/tree/413f2bfd31100187eb6c2d632c9cbf12e3115494) · [Lean 4.28.0](https://github.com/project-numina/BrascampLieb/blob/413f2bfd31100187eb6c2d632c9cbf12e3115494/lean-toolchain)
- **Control the modulus of a holomorphic function inside a disk** · 从实部上界估计圆盘内全纯函数的模
  - [`borelCaratheodory'`](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/StrongPNT.lean#L106) · [See use / 看用法](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/StrongPNT.lean#L194) · [PrimeNumberTheoremAnd](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/tree/471f10c8164d59ed782680c5cd5d884e632e43c9) · [Lean 4.36.0](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/lean-toolchain)
- **Rewrite a partial Fourier sum as a convolution with the Dirichlet kernel** · 把傅里叶部分和改写为与狄利克雷核的卷积
  - [`partialFourierSum_eq_conv_dirichletKernel`](https://github.com/fpvandoorn/carleson/blob/3778cdb71233370b1f651dbb138ce27e058be476/Carleson/Classical/DirichletKernel.lean#L175) · [See use / 看用法](https://github.com/fpvandoorn/carleson/blob/3778cdb71233370b1f651dbb138ce27e058be476/Carleson/Classical/DirichletKernel.lean#L214) · [Carleson](https://github.com/fpvandoorn/carleson/tree/3778cdb71233370b1f651dbb138ce27e058be476) · [Lean 4.36.0-rc1](https://github.com/fpvandoorn/carleson/blob/3778cdb71233370b1f651dbb138ce27e058be476/lean-toolchain)

<a name="combinatorics"></a>

## Combinatorics and graphs · 组合与图论

- **Obtain a nowhere-zero flow on a cubic expansion to build a cycle double cover** · 在三正则扩张图上取处处非零流，构造圈双覆盖
  - [`CDCLean.FiniteGraph.jaegerKilpatrickEightFlow`](https://github.com/openai/cdc-lean/blob/577e9d9ea326d520f80672ee69b830bf1d513df5/CDCLean/JaegerKilpatrick.lean#L1205) · [See use / 看用法](https://github.com/openai/cdc-lean/blob/577e9d9ea326d520f80672ee69b830bf1d513df5/CDCLean/Main.lean#L66) · [cdc-lean](https://github.com/openai/cdc-lean/tree/577e9d9ea326d520f80672ee69b830bf1d513df5) · [Lean 4.31.0](https://github.com/openai/cdc-lean/blob/577e9d9ea326d520f80672ee69b830bf1d513df5/lean-toolchain)
- **Remove empty bags from a tree decomposition** · 从树分解中去除空袋
  - [`OAI.BoundedTreewidthL1.nonempty_tree_decomposition`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/Combinatorics/TreewidthL1/Main.lean#L11) · [See use / 看用法](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/Combinatorics/TreewidthL1/Main.lean#L153) · [math](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI) · [Lean 4.34.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/lean-toolchain)
- **Simplify an alternating binomial sum in a spectral calculation** · 在谱计算中化简交错二项式和
  - [`Papers.arxiv_2407_14091.alt_binomial_identity`](https://github.com/google-deepmind/formal-papers-2024/blob/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091/Papers/arxiv_2407_14091/SpectralInequalities.lean#L381) · [See use / 看用法](https://github.com/google-deepmind/formal-papers-2024/blob/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091/Papers/arxiv_2407_14091/SpectralInequalities.lean#L477) · [formal-papers-2024](https://github.com/google-deepmind/formal-papers-2024/tree/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091) · [Lean 4.36.0](https://github.com/google-deepmind/formal-papers-2024/blob/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091/lean-toolchain)
- **Specialize a minimum-degree bound for intersecting families to Fin n** · 把相交集族的最小度上界用于 Fin n
  - [`Papers.arxiv_2407_14091.minDegreeAt_le_choose_of_sized_intersecting`](https://github.com/google-deepmind/formal-papers-2024/blob/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091/Papers/arxiv_2407_14091/MainTheorem.lean#L782) · [See use / 看用法](https://github.com/google-deepmind/formal-papers-2024/blob/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091/Papers/arxiv_2407_14091/MainTheorem.lean#L836) · [formal-papers-2024](https://github.com/google-deepmind/formal-papers-2024/tree/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091) · [Lean 4.36.0](https://github.com/google-deepmind/formal-papers-2024/blob/ddfd8d4fc6153b3db68d4d48a269a10cba85e6a3/arxiv/2407.14091/lean-toolchain)
- **Use an energy estimate in the proof of Chang’s lemma** · 用能量估计证明 Chang 引理
  - [`spec_hoelder`](https://github.com/YaelDillies/apap/blob/7ef26d9ffddbd9a8ee7a297e23712a7792e6ce93/APAP/Prereqs/Chang.lean#L169) · [See use / 看用法](https://github.com/YaelDillies/apap/blob/7ef26d9ffddbd9a8ee7a297e23712a7792e6ce93/APAP/Prereqs/Chang.lean#L193) · [APAP](https://github.com/YaelDillies/apap/tree/7ef26d9ffddbd9a8ee7a297e23712a7792e6ce93) · [Lean 4.37.0-rc1](https://github.com/YaelDillies/apap/blob/7ef26d9ffddbd9a8ee7a297e23712a7792e6ce93/lean-toolchain)

<a name="geometry"></a>

## Geometry and topology · 几何与拓扑

- **Apply sphere eversion in a three-dimensional inner product space** · 在三维内积空间中使用球面外翻定理
  - [`sphere_eversion_of_loc`](https://github.com/leanprover-community/sphere-eversion/blob/33ab3d626854a0f0f04ed5772e3102d652e96475/SphereEversion/Local/SphereEversion.lean#L416) · [See use / 看用法](https://github.com/leanprover-community/sphere-eversion/blob/33ab3d626854a0f0f04ed5772e3102d652e96475/SphereEversion/Local/SphereEversion.lean#L441) · [Sphere Eversion](https://github.com/leanprover-community/sphere-eversion/tree/33ab3d626854a0f0f04ed5772e3102d652e96475) · [Lean 4.35.0](https://github.com/leanprover-community/sphere-eversion/blob/33ab3d626854a0f0f04ed5772e3102d652e96475/lean-toolchain)
- **Construct a local homotopy by improving a formal solution** · 改进形式解以构造局部同伦
  - [`RelLoc.FormalSol.improve`](https://github.com/leanprover-community/sphere-eversion/blob/33ab3d626854a0f0f04ed5772e3102d652e96475/SphereEversion/Local/HPrinciple.lean#L453) · [See use / 看用法](https://github.com/leanprover-community/sphere-eversion/blob/33ab3d626854a0f0f04ed5772e3102d652e96475/SphereEversion/Local/HPrinciple.lean#L558) · [Sphere Eversion](https://github.com/leanprover-community/sphere-eversion/tree/33ab3d626854a0f0f04ed5772e3102d652e96475) · [Lean 4.35.0](https://github.com/leanprover-community/sphere-eversion/blob/33ab3d626854a0f0f04ed5772e3102d652e96475/lean-toolchain)
- **Transfer the volume of an E₈ fundamental domain to another basis** · 换基后计算 E₈ 格基本域的体积
  - [`E8Basis_volume`](https://github.com/thefundamentaltheor3m/Sphere-Packing-Lean/blob/9cc76ab7daf2fb673bdd8b27802f570042aaa890/SpherePacking/Basic/E8.lean#L648) · [See use / 看用法](https://github.com/thefundamentaltheor3m/Sphere-Packing-Lean/blob/9cc76ab7daf2fb673bdd8b27802f570042aaa890/SpherePacking/Basic/E8.lean#L670) · [Sphere Packing](https://github.com/thefundamentaltheor3m/Sphere-Packing-Lean/tree/9cc76ab7daf2fb673bdd8b27802f570042aaa890) · [Lean 4.37.0-rc1](https://github.com/thefundamentaltheor3m/Sphere-Packing-Lean/blob/9cc76ab7daf2fb673bdd8b27802f570042aaa890/lean-toolchain)

<a name="probability"></a>

## Probability and statistics · 概率与统计

- **Apply Bernstein’s inequality to a sum of sub-exponential variables** · 对次指数随机变量之和使用 Bernstein 不等式
  - [`HighDimProb.bernstein_sum_subExponential`](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Bernstein.lean#L858) · [See use / 看用法](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProbJudge/Concentration/BernsteinUse.lean#L26) · [HighDimProb](https://github.com/dududuguo/HighDimProb/tree/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae) · [Lean 4.29.1](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/lean-toolchain)
- **Bound deviations of a sum of independent bounded variables** · 用 Hoeffding 不等式控制独立有界随机变量之和的偏差
  - [`HighDimProb.hoeffding_sum_bounded`](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L654) · [See use / 看用法](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProbJudge/Concentration/HoeffdingUse.lean#L24) · [HighDimProb](https://github.com/dududuguo/HighDimProb/tree/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae) · [Lean 4.29.1](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/lean-toolchain)
- **Preserve independence when centering random variables** · 随机变量中心化后保持独立性
  - [`HighDimProb.iIndepFun_centered_of_iIndepFun`](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L41) · [See use / 看用法](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L696) · [HighDimProb](https://github.com/dududuguo/HighDimProb/tree/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae) · [Lean 4.29.1](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/lean-toolchain)
- **Prove mean zero for the totalized Walsh integral on its integration domain** · 在可积条件下，用 L² 情形证明 Walsh 积分的期望为零
  - [`WalshIntegral.Integral.integral_walshL2`](https://github.com/chenle02/walsh-integral-lean/blob/f157a015736c858563144d58cfa4b05abd347d98/WalshIntegral/Integral.lean#L804) · [See use / 看用法](https://github.com/chenle02/walsh-integral-lean/blob/f157a015736c858563144d58cfa4b05abd347d98/WalshIntegral/Integral.lean#L823) · [walsh-integral-lean](https://github.com/chenle02/walsh-integral-lean/tree/f157a015736c858563144d58cfa4b05abd347d98) · [Lean 4.35.0](https://github.com/chenle02/walsh-integral-lean/blob/f157a015736c858563144d58cfa4b05abd347d98/lean-toolchain)
- **Turn almost-sure bounds and zero mean into a sub-Gaussian MGF bound** · 由几乎处处有界和零均值推出次高斯矩母函数界
  - [`HighDimProb.centeredSubGaussianMGF_of_ae_mem_Icc_of_centered`](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L316) · [See use / 看用法](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L380) · [HighDimProb](https://github.com/dududuguo/HighDimProb/tree/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae) · [Lean 4.29.1](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/lean-toolchain)

<a name="learning"></a>

## Machine learning · 机器学习

- **Rewrite the dot product in the proof of the mean squared error formula** · 用向量内积改写张量点积，推导均方误差公式
  - [`TorchLean.Tensor.dot_eq_inner_toVec`](https://github.com/lean-dojo/TorchLean/blob/4f43acc1bd285397f721579fff52185afc554df2/TorchLean/NN/Vec.lean#L105) · [See use / 看用法](https://github.com/lean-dojo/TorchLean/blob/4f43acc1bd285397f721579fff52185afc554df2/TorchLean/NN/Tape/RealNode/MSE.lean#L40) · [TorchLean](https://github.com/lean-dojo/TorchLean/tree/4f43acc1bd285397f721579fff52185afc554df2) · [Lean 4.36.0](https://github.com/lean-dojo/TorchLean/blob/4f43acc1bd285397f721579fff52185afc554df2/lean-toolchain)
