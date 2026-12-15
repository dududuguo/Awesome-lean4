<!-- Generated from topics.json and data/*.json with python code/awesome.py --readme -->
<a name="overview"></a>

# Number theory · 数论

[All subjects](../README.md) · [中文目录](../README_zh.md) · [By team](teams.md) · [使用说明 / Guide](usage.md)

[Submit a project / 提交项目](../CONTRIBUTING.md) · [data/number-theory.json](../data/number-theory.json)

- [Primes and sieves · 素数分布与筛法](#primes) (13)
- [Zeta and L-functions · ζ 函数与 L 函数](#zeta) (15)
- [Fermat’s last theorem · 费马大定理](#flt) (4)
- [Modular forms · 模形式](#modular-forms) (8)
- [Partitions and q-series · 整数分拆与 q 级数](#partitions) (15)
- [Number fields and class field theory · 代数数论与类域论](#number-fields) (15)
- [Diophantine problems and arithmetic geometry · 丢番图问题与算术几何](#diophantine) (12)
- [Arithmetic functions and integer sequences · 算术函数与整数序列](#arithmetic) (16)
- [Irrationality and transcendence · 无理性与超越数](#irrationality) (4)
- [Exponential sums · 指数和](#exponential-sums) (2)

<a name="primes"></a>

## Primes and sieves · 素数分布与筛法

- [Additive sieves](https://github.com/ElNando888/KrafftSieve/tree/8484ed7f8adb23ec03dc797268854d2f1e80dbea) · `ElNando888/KrafftSieve` · [Lean 4.32.0](https://github.com/ElNando888/KrafftSieve/blob/8484ed7f8adb23ec03dc797268854d2f1e80dbea/lean-toolchain)
- [Bombieri–Vinogradov theorem](https://github.com/amellendijk/lean-bombieri-vinogradov/tree/74b68e7cde98ee68fc3764cb5f5cbc5278a7cb82) · `amellendijk/lean-bombieri-vinogradov` · [Lean 4.35.0](https://github.com/amellendijk/lean-bombieri-vinogradov/blob/74b68e7cde98ee68fc3764cb5f5cbc5278a7cb82/lean-toolchain)
- [Bounded gaps between primes · 212](https://github.com/AxiomMath/BGP212/tree/6641780bb6bab050fd400a348ba759d233e34fad) · `AxiomMath/BGP212` · [Lean 4.33.0-rc1](https://github.com/AxiomMath/BGP212/blob/6641780bb6bab050fd400a348ba759d233e34fad/lean-toolchain)
- [Bounded prime gaps](https://github.com/AxiomMath/PrimeGapsLib/tree/1faa7b14e82ddebc2772dfb9153922f01b106477) · `AxiomMath/PrimeGapsLib` · [Lean 4.33.0-rc1](https://github.com/AxiomMath/PrimeGapsLib/blob/1faa7b14e82ddebc2772dfb9153922f01b106477/lean-toolchain)
  - [Prime gap ≤ 246 assuming Bombieri–Vinogradov](https://github.com/AxiomMath/PrimeGapsLib/blob/1faa7b14e82ddebc2772dfb9153922f01b106477/PrimeGaps/Bounded246.lean#L21)
- [Chen’s theorem · Goldbach 1+2](https://github.com/subfish-zhou/goldbach-lean/tree/9d4c3a4010d42aedd9e7231bf94386019cfffccc) · `subfish-zhou/goldbach-lean` · [Lean 4.33.0-rc1](https://github.com/subfish-zhou/goldbach-lean/blob/9d4c3a4010d42aedd9e7231bf94386019cfffccc/lean-toolchain)
- [Miller–Rabin primality testing](https://github.com/hanwenzhu/miller-rabin/tree/9042c23578732ec7a8609ea8a569f58d81614c8c) · `hanwenzhu/miller-rabin` · [Lean 4.22.0](https://github.com/hanwenzhu/miller-rabin/blob/9042c23578732ec7a8609ea8a569f58d81614c8c/lean-toolchain)
- [Primality certificates](https://github.com/b-mehta/PrimeCert/tree/4ea925fb4fb292dc74072231fd81c35569111dcf) · `b-mehta/PrimeCert` · [Lean 4.37.0-rc2](https://github.com/b-mehta/PrimeCert/blob/4ea925fb4fb292dc74072231fd81c35569111dcf/lean-toolchain)
- [Prime gaps](https://github.com/kkaunda/spgf/tree/0b5d5bbf84ef3ed705c2ed62e3b0e8a21ff6927a) · `kkaunda/spgf` · [Lean 4.21.0-rc3](https://github.com/kkaunda/spgf/blob/0b5d5bbf84ef3ed705c2ed62e3b0e8a21ff6927a/lean-toolchain)
- [Prime number theorem and analytic number theory](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/tree/471f10c8164d59ed782680c5cd5d884e632e43c9) · `AlexKontorovich/PrimeNumberTheoremAnd` · [Lean 4.36.0](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/lean-toolchain)
  - [Strong prime number theorem](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/StrongPNT.lean#L2922) · [Zeta zero-free region](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/StrongPNT.lean#L2885) ([Use / 用法](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/StrongPNT.lean#L2903)) · [Borel–Carathéodory bound](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/StrongPNT.lean#L106) ([Use / 用法](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/StrongPNT.lean#L194))
- [Selberg sieve](https://github.com/amellendijk/selberg-sieve4/tree/64530a38a1e7e32357e1be8462dbfce5e445919a) · `amellendijk/selberg-sieve4` · [Lean 4.7.0-rc2](https://github.com/amellendijk/selberg-sieve4/blob/64530a38a1e7e32357e1be8462dbfce5e445919a/lean-toolchain)
- [Strong prime number theorem](https://github.com/math-inc/strongpnt/tree/2f5835c322314f55f1026ec2f139d704b7c45c69) · `math-inc/strongpnt` · [Lean 4.21.0](https://github.com/math-inc/strongpnt/blob/2f5835c322314f55f1026ec2f139d704b7c45c69/lean-toolchain)
- [Exponent pairs](https://github.com/teorth/expdb/tree/b6152785cc500eb1cb893d6799883d1f5aaff41b) · `teorth/expdb` · [Lean 4.32.0](https://github.com/teorth/expdb/blob/b6152785cc500eb1cb893d6799883d1f5aaff41b/lean-toolchain)
- [Partially regular primes](https://github.com/AxiomMath/partial-regularity/tree/90e9fef30ec4deaab84034917424b011f4341ec7) · `AxiomMath/partial-regularity` · [Lean 4.34.0-rc2](https://github.com/AxiomMath/partial-regularity/blob/90e9fef30ec4deaab84034917424b011f4341ec7/lean-toolchain)

[↑ Top](#overview)

<a name="zeta"></a>

## Zeta and L-functions · ζ 函数与 L 函数

- [Critical and distinct zeros of the Riemann zeta function](https://github.com/AxiomMath/ZetaZerosV2/tree/1d7edeb4e67096f9da1b37cd4b763e8b73886655) · `AxiomMath/ZetaZerosV2` · [Lean 4.34.0-rc2](https://github.com/AxiomMath/ZetaZerosV2/blob/1d7edeb4e67096f9da1b37cd4b763e8b73886655/lean-toolchain)
- [Dedekind zeta functions of totally real fields](https://github.com/AxiomMath/erh-totally-real/tree/c578e9b1b80b7d649bde82eb8f0ff02d176ae301) · `AxiomMath/erh-totally-real` · [Lean 4.36.0](https://github.com/AxiomMath/erh-totally-real/blob/c578e9b1b80b7d649bde82eb8f0ff02d176ae301/lean-toolchain)
- [Dedekind zeta zero-free region](https://github.com/AxiomMath/DedekindZetaZeroFree/tree/15f9d0d31f2336fbc38f8c111e8d3b46e337bfe4) · `AxiomMath/DedekindZetaZeroFree` · [Lean 4.36.0](https://github.com/AxiomMath/DedekindZetaZeroFree/blob/15f9d0d31f2336fbc38f8c111e8d3b46e337bfe4/lean-toolchain)
- [Euler products](https://github.com/MichaelStollBayreuth/EulerProducts/tree/47a2bf2836d6b67c10ac3936140d4c69a6767fa8) · `MichaelStollBayreuth/EulerProducts` · [Lean 4.29.0](https://github.com/MichaelStollBayreuth/EulerProducts/blob/47a2bf2836d6b67c10ac3936140d4c69a6767fa8/lean-toolchain)
- [Jensen polynomials for Riemann and Dedekind zeta functions](https://github.com/AxiomMath/RiemannJensen/tree/99f4e82d63ea2decb9a671d7e49595b7f79dcee6) · `AxiomMath/RiemannJensen` · [Lean 4.36.0](https://github.com/AxiomMath/RiemannJensen/blob/99f4e82d63ea2decb9a671d7e49595b7f79dcee6/lean-toolchain)
- [RH and Dirichlet GRH · mirror of Levent Alpöge’s November 2026 release](https://github.com/tamnd/riemann-lean/tree/54f24d40f22dda515b978dfacfb3164991d30317/lean) · `tamnd/riemann-lean` · [Lean 4.33.1](https://github.com/tamnd/riemann-lean/blob/54f24d40f22dda515b978dfacfb3164991d30317/lean/lean-toolchain)
  - [RH declaration · release mirror](https://github.com/tamnd/riemann-lean/blob/54f24d40f22dda515b978dfacfb3164991d30317/lean/src/Main.lean#L4)
- [Riemann hypothesis and Dirichlet GRH · community adaptation of Levent Alpöge’s work](https://github.com/leanprover-community/riemann-hypothesis/tree/5b1449801724868df8f2f0d652a040ebc48421c8) · `leanprover-community/riemann-hypothesis` · [Lean 4.37.0-rc1](https://github.com/leanprover-community/riemann-hypothesis/blob/5b1449801724868df8f2f0d652a040ebc48421c8/lean-toolchain)
  - [RH declaration · community version](https://github.com/leanprover-community/riemann-hypothesis/blob/5b1449801724868df8f2f0d652a040ebc48421c8/src/Main.lean#L9) · [Dirichlet L-function zeros](https://github.com/leanprover-community/riemann-hypothesis/blob/5b1449801724868df8f2f0d652a040ebc48421c8/src/Main.lean#L21) ([Use / 用法](https://github.com/leanprover-community/riemann-hypothesis/blob/5b1449801724868df8f2f0d652a040ebc48421c8/src/Main.lean#L26))
- [Riemann hypothesis for curves over finite fields](https://github.com/math-inc/RiemannHypothesisCurves/tree/c99880dff2a087d59147ab832074379ac28f7e68) · `math-inc/RiemannHypothesisCurves` · [Lean 4.26.0-rc2](https://github.com/math-inc/RiemannHypothesisCurves/blob/c99880dff2a087d59147ab832074379ac28f7e68/lean-toolchain)
- [Robin’s criterion for the Riemann hypothesis](https://github.com/kimihiro64/Robin1984/tree/5d462e9160c92b76c0bcf28f85fe7715b7024acc) · `kimihiro64/Robin1984` · [Lean 4.33.1](https://github.com/kimihiro64/Robin1984/blob/5d462e9160c92b76c0bcf28f85fe7715b7024acc/lean-toolchain)
- [Simple zeros of the Riemann zeta function](https://github.com/AxiomMath/ZetaZeros/tree/4bcaf70e544506c311d83a5a5b143a134b9fc5f7) · `AxiomMath/ZetaZeros` · [Lean 4.34.0-rc2](https://github.com/AxiomMath/ZetaZeros/blob/4bcaf70e544506c311d83a5a5b143a134b9fc5f7/lean-toolchain)
- [Valuations and zeta rigidity](https://github.com/TintifaxTheGreat/zeta-rigidity/tree/ac9a69170c5c08c662f0d46e5c46ccf3a7d34da1) · `TintifaxTheGreat/zeta-rigidity` · [Lean 4.34.1](https://github.com/TintifaxTheGreat/zeta-rigidity/blob/ac9a69170c5c08c662f0d46e5c46ccf3a7d34da1/lean-toolchain)
- [Zeta zeros on the critical line · Alpöge and Furman](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b/zeta23) · `anthropics/formal-math` · [Lean 4.33.0-rc2](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/zeta23/lean-toolchain)
  - [Simple zeros on the critical line](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/zeta23/Solution.lean#L60)
- [Zeta zeros up to bounded height](https://github.com/smmercuri/zeta/tree/af5c233dc3916fb515e39cd8c3902b1c7615c2bf) · `smmercuri/zeta` · [Lean 4.35.0](https://github.com/smmercuri/zeta/blob/af5c233dc3916fb515e39cd8c3902b1c7615c2bf/lean-toolchain)
- [Prime number theorem and analytic number theory](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/tree/471f10c8164d59ed782680c5cd5d884e632e43c9) · `AlexKontorovich/PrimeNumberTheoremAnd` · [Lean 4.36.0](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/lean-toolchain)
  - [Zeta zero-free region](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/StrongPNT.lean#L2885) ([Use / 用法](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/blob/471f10c8164d59ed782680c5cd5d884e632e43c9/PrimeNumberTheoremAnd/StrongPNT.lean#L2903))
- [Strong prime number theorem](https://github.com/math-inc/strongpnt/tree/2f5835c322314f55f1026ec2f139d704b7c45c69) · `math-inc/strongpnt` · [Lean 4.21.0](https://github.com/math-inc/strongpnt/blob/2f5835c322314f55f1026ec2f139d704b7c45c69/lean-toolchain)

[↑ Top](#overview)

<a name="flt"></a>

## Fermat’s last theorem · 费马大定理

- [Fermat’s last theorem for exponent three](https://github.com/riccardobrasca/flt3/tree/e7f8239dc11ee1734bdc597131d76fb780bcf3ba) · `riccardobrasca/flt3` · [Lean 4.9.0-rc3](https://github.com/riccardobrasca/flt3/blob/e7f8239dc11ee1734bdc597131d76fb780bcf3ba/lean-toolchain)
- [Fermat’s last theorem for odd regular primes](https://github.com/leanprover-community/flt-regular/tree/e66a0cf8a2a9712c414788a98d1020fd8fa52d32) · `leanprover-community/flt-regular` · [Lean 4.37.0-rc1](https://github.com/leanprover-community/flt-regular/blob/e66a0cf8a2a9712c414788a98d1020fd8fa52d32/lean-toolchain)
  - [FLT for odd regular primes](https://github.com/leanprover-community/flt-regular/blob/e66a0cf8a2a9712c414788a98d1020fd8fa52d32/FltRegular/FltRegular.lean#L21) · [Kummer’s lemma](https://github.com/leanprover-community/flt-regular/blob/e66a0cf8a2a9712c414788a98d1020fd8fa52d32/FltRegular/NumberTheory/KummersLemma/KummersLemma.lean#L51)
- [Fermat’s last theorem · Imperial College project](https://github.com/ImperialCollegeLondon/FLT/tree/d8c19373a2800e8c658e5a8aa59d87f565ef30c7) · `ImperialCollegeLondon/FLT` · [Lean 4.36.0](https://github.com/ImperialCollegeLondon/FLT/blob/d8c19373a2800e8c658e5a8aa59d87f565ef30c7/lean-toolchain)
  - [Frey curve at bad primes](https://github.com/ImperialCollegeLondon/FLT/blob/d8c19373a2800e8c658e5a8aa59d87f565ef30c7/FLT/FreyCurve/Basic.lean#L157) · [Uniformizer decomposition](https://github.com/ImperialCollegeLondon/FLT/blob/d8c19373a2800e8c658e5a8aa59d87f565ef30c7/FLT/DedekindDomain/AdicValuation.lean#L498) ([Use / 用法](https://github.com/ImperialCollegeLondon/FLT/blob/d8c19373a2800e8c658e5a8aa59d87f565ef30c7/FLT/DedekindDomain/AdicValuation.lean#L525))
- [Fermat’s last theorem · research artifact](https://github.com/anthropics/fermats-last-theorem/tree/6e837e75355538c7f80bab5b956861e86c4eacc2) · `anthropics/fermats-last-theorem` · [Lean 4.33.1](https://github.com/anthropics/fermats-last-theorem/blob/6e837e75355538c7f80bab5b956861e86c4eacc2/lean-toolchain)
  - [Fermat’s last theorem](https://github.com/anthropics/fermats-last-theorem/blob/6e837e75355538c7f80bab5b956861e86c4eacc2/Theorems/Thm_fermat_last_theorem.lean#L128)

[↑ Top](#overview)

<a name="modular-forms"></a>

## Modular forms · 模形式

- [Eulerian series and modularity](https://github.com/AxiomMath/EulerianModularity/tree/76ee2c56f22aac1c6ee40959e8275597e3d27729) · `AxiomMath/EulerianModularity` · [Lean 4.34.0](https://github.com/AxiomMath/EulerianModularity/blob/76ee2c56f22aac1c6ee40959e8275597e3d27729/lean-toolchain)
- [Ramanujan tau values assuming abc](https://github.com/AxiomMath/ramanujan-tau-misses-primes/tree/58669f754852dbd4b7afa061b0272bd93ecf35b4) · `AxiomMath/ramanujan-tau-misses-primes` · [Lean 4.34.0-rc2](https://github.com/AxiomMath/ramanujan-tau-misses-primes/blob/58669f754852dbd4b7afa061b0272bd93ecf35b4/lean-toolchain)
- [Ramanujan–Petersson conjecture](https://github.com/AxiomMath/RamanujanPetersson/tree/370925d38490a88e5e8c302ea3a9086279eb8f2b) · `AxiomMath/RamanujanPetersson` · [Lean 4.36.0](https://github.com/AxiomMath/RamanujanPetersson/blob/370925d38490a88e5e8c302ea3a9086279eb8f2b/lean-toolchain)
- [Supersingular congruences and modular forms](https://github.com/AxiomMath/SupersingularCongruences/tree/e2764c15b50f13b6977d681211c17d6b8fc05635) · `AxiomMath/SupersingularCongruences` · [Lean 4.34.0](https://github.com/AxiomMath/SupersingularCongruences/blob/e2764c15b50f13b6977d681211c17d6b8fc05635/lean-toolchain)
- [Ternary polynomial relations and cusp form periods](https://github.com/AxiomMath/TernaryPoly/tree/28679d7cad438a91a732422d4ab1b184ae17e532) · `AxiomMath/TernaryPoly` · [Lean 4.35.0-rc3](https://github.com/AxiomMath/TernaryPoly/blob/28679d7cad438a91a732422d4ab1b184ae17e532/lean-toolchain)
- [Analytic ranks of quadratic twists](https://github.com/AxiomMath/AnalyticRankExpDecay/tree/9784152c35f9c219f05f4c332e60add229d07366) · `AxiomMath/AnalyticRankExpDecay` · [Lean 4.36.0](https://github.com/AxiomMath/AnalyticRankExpDecay/blob/9784152c35f9c219f05f4c332e60add229d07366/lean-toolchain)
- [Elliptic corrections for higher Dyson rank](https://github.com/AxiomMath/HigherDyson2/tree/ca49de6f25b4e2658ad155d5cff9acfa27dbaffa) · `AxiomMath/HigherDyson2` · [Lean 4.35.0-rc2](https://github.com/AxiomMath/HigherDyson2/blob/ca49de6f25b4e2658ad155d5cff9acfa27dbaffa/lean-toolchain)
- [Higher Dyson rank and mock modularity](https://github.com/AxiomMath/HigherDyson3/tree/1ac34d8d93279abed3204f7a63e87d8236599346) · `AxiomMath/HigherDyson3` · [Lean 4.34.0](https://github.com/AxiomMath/HigherDyson3/blob/1ac34d8d93279abed3204f7a63e87d8236599346/lean-toolchain)

[↑ Top](#overview)

<a name="partitions"></a>

## Partitions and q-series · 整数分拆与 q 级数

- [Elliptic corrections for higher Dyson rank](https://github.com/AxiomMath/HigherDyson2/tree/ca49de6f25b4e2658ad155d5cff9acfa27dbaffa) · `AxiomMath/HigherDyson2` · [Lean 4.35.0-rc2](https://github.com/AxiomMath/HigherDyson2/blob/ca49de6f25b4e2658ad155d5cff9acfa27dbaffa/lean-toolchain)
- [Higher Dyson rank and mock modularity](https://github.com/AxiomMath/HigherDyson3/tree/1ac34d8d93279abed3204f7a63e87d8236599346) · `AxiomMath/HigherDyson3` · [Lean 4.34.0](https://github.com/AxiomMath/HigherDyson3/blob/1ac34d8d93279abed3204f7a63e87d8236599346/lean-toolchain)
- [Odd values of the partition function](https://github.com/AxiomMath/PartitionZheng/tree/9bfb4326c4ea1e00016a842d7cc145e5c4e0684a) · `AxiomMath/PartitionZheng` · [Lean 4.34.0-rc2](https://github.com/AxiomMath/PartitionZheng/blob/9bfb4326c4ea1e00016a842d7cc145e5c4e0684a/lean-toolchain)
- [Parity of partition numbers](https://github.com/AxiomMath/NewmanParity/tree/bf2d97629a00fdf68175442a1908b1cbf6ce7f45) · `AxiomMath/NewmanParity` · [Lean 4.37.0-rc2](https://github.com/AxiomMath/NewmanParity/blob/bf2d97629a00fdf68175442a1908b1cbf6ce7f45/lean-toolchain)
- [q-series theory](https://github.com/AxiomMath/QSeriesLib/tree/17dee1264538f988d6a2c1aeb028b417601bfe84) · `AxiomMath/QSeriesLib` · [Lean 4.34.0-rc1](https://github.com/AxiomMath/QSeriesLib/blob/17dee1264538f988d6a2c1aeb028b417601bfe84/lean-toolchain)
- [Rogers–Ramanujan identities](https://github.com/AxiomMath/RR_a3/tree/a732b1a5e38bba7af39a344ed627f903c79b0ba0) · `AxiomMath/RR_a3` · [Lean 4.33.0-rc2](https://github.com/AxiomMath/RR_a3/blob/a732b1a5e38bba7af39a344ed627f903c79b0ba0/lean-toolchain)
- [Rogers–Ramanujan identities and q-series](https://github.com/AxiomMath/RogersRamanujan/tree/dd2ad2fe532b84a189812a30e3d3aec15a87eb60) · `AxiomMath/RogersRamanujan` · [Lean 4.36.0](https://github.com/AxiomMath/RogersRamanujan/blob/dd2ad2fe532b84a189812a30e3d3aec15a87eb60/lean-toolchain)
- [Rogers–Ramanujan identities from algebraic curves](https://github.com/AxiomMath/HJO/tree/6a58dfa6ab98bd35d841cb2cf8fd9081f62fad03) · `AxiomMath/HJO` · [Lean 4.34.0-rc1](https://github.com/AxiomMath/HJO/blob/6a58dfa6ab98bd35d841cb2cf8fd9081f62fad03/lean-toolchain)
- [Small cases of HJO at a = 3](https://github.com/AxiomMath/HJOa3Small/tree/ca38932c74e34e43610e4ad1e18123babd4eae10) · `AxiomMath/HJOa3Small` · [Lean 4.33.0-rc2](https://github.com/AxiomMath/HJOa3Small/blob/ca38932c74e34e43610e4ad1e18123babd4eae10/lean-toolchain)
- [Andrews–Dhar bijection](https://github.com/AxiomMath/andrews_dhar_problem/tree/83da63f4cfb460406c4d24c106bc9e476e7aff87) · `AxiomMath/andrews_dhar_problem` · [Lean 4.28.0](https://github.com/AxiomMath/andrews_dhar_problem/blob/83da63f4cfb460406c4d24c106bc9e476e7aff87/lean-toolchain)
- [Berkovich–Uncu partition bijection](https://github.com/AxiomMath/BerkovichUncu/tree/4edf19b8d83fbed7a54dd0e1adc39af7ffb3cf47) · `AxiomMath/BerkovichUncu` · [Lean 4.36.0](https://github.com/AxiomMath/BerkovichUncu/blob/4edf19b8d83fbed7a54dd0e1adc39af7ffb3cf47/lean-toolchain)
- [Eulerian series and modularity](https://github.com/AxiomMath/EulerianModularity/tree/76ee2c56f22aac1c6ee40959e8275597e3d27729) · `AxiomMath/EulerianModularity` · [Lean 4.34.0](https://github.com/AxiomMath/EulerianModularity/blob/76ee2c56f22aac1c6ee40959e8275597e3d27729/lean-toolchain)
- [Fractional Gaussian binomial coefficients](https://github.com/AxiomMath/QBinomialTrace/tree/78101ae7e977d8c415c05bf7c3aafd548120ca8f) · `AxiomMath/QBinomialTrace` · [Lean 4.36.0](https://github.com/AxiomMath/QBinomialTrace/blob/78101ae7e977d8c415c05bf7c3aafd548120ca8f/lean-toolchain)
- [Pentagonal number theorem](https://github.com/wwylele/PentagonalNumberTheorem/tree/07ed8a020453aa406d73801182c7ce85c7c9d4cc) · `wwylele/PentagonalNumberTheorem` · [Lean 4.26.0-rc2](https://github.com/wwylele/PentagonalNumberTheorem/blob/07ed8a020453aa406d73801182c7ce85c7c9d4cc/lean-toolchain)
- [Reciprocals of partition polynomials](https://github.com/AxiomMath/PartitionPolynomial/tree/b2a9e8d75cc76e5c432f15f668c18826a9abab80) · `AxiomMath/PartitionPolynomial` · [Lean 4.28.0](https://github.com/AxiomMath/PartitionPolynomial/blob/b2a9e8d75cc76e5c432f15f668c18826a9abab80/lean-toolchain)

[↑ Top](#overview)

<a name="number-fields"></a>

## Number fields and class field theory · 代数数论与类域论

- [Algebraic numbers and number field arithmetic](https://github.com/leanprover/hex-number-field/tree/02723e08f9f2f343f51e27ae2a796304154bf0e9) · `leanprover/hex-number-field` · [Lean 4.35.0](https://github.com/leanprover/hex-number-field/blob/02723e08f9f2f343f51e27ae2a796304154bf0e9/lean-toolchain)
- [Class field theory · Clay summer school](https://github.com/kbuzzard/ClassFieldTheory/tree/f11a56b6c915addc6bab9f831cfca67c286e017e) · `kbuzzard/ClassFieldTheory` · [Lean 4.36.0-rc2](https://github.com/kbuzzard/ClassFieldTheory/blob/f11a56b6c915addc6bab9f831cfca67c286e017e/lean-toolchain)
- [Divisibility of Moore determinants](https://github.com/AxiomMath/GranvilleMoore/tree/16181f1f6a46d3001c1011c8947df13bcede948c) · `AxiomMath/GranvilleMoore` · [Lean 4.34.0-rc2](https://github.com/AxiomMath/GranvilleMoore/blob/16181f1f6a46d3001c1011c8947df13bcede948c/lean-toolchain)
- [Iwasawa theory](https://github.com/acmepjz/lean-iwasawa/tree/7fffeb8c80fbe13f989f318c23cbb0dcf2230092) · `acmepjz/lean-iwasawa` · [Lean 4.33.0-rc1](https://github.com/acmepjz/lean-iwasawa/blob/7fffeb8c80fbe13f989f318c23cbb0dcf2230092/lean-toolchain)
- [Kummer’s regularity criterion](https://github.com/riccardobrasca/KummerCriterion/tree/972cab3c64ec7f9fdc889efb33f792ed12fc13cb) · `riccardobrasca/KummerCriterion` · [Lean 4.34.0-rc2](https://github.com/riccardobrasca/KummerCriterion/blob/972cab3c64ec7f9fdc889efb33f792ed12fc13cb/lean-toolchain)
- [Local and global class field theory](https://github.com/n-yamaguchi-0729/ClassFieldTheory/tree/fbd320cd8b1b06487c58227e92eb135794267709) · `n-yamaguchi-0729/ClassFieldTheory` · [Lean 4.35.0-rc2](https://github.com/n-yamaguchi-0729/ClassFieldTheory/blob/fbd320cd8b1b06487c58227e92eb135794267709/lean-toolchain)
- [Local compactness of the adele ring](https://github.com/smmercuri/adele-ring_locally-compact/tree/e8e34608c139ee95a1e21d9d24f138524196a2e1) · `smmercuri/adele-ring_locally-compact` · [Lean 4.10.0-rc2](https://github.com/smmercuri/adele-ring_locally-compact/blob/e8e34608c139ee95a1e21d9d24f138524196a2e1/lean-toolchain)
- [Partially regular primes](https://github.com/AxiomMath/partial-regularity/tree/90e9fef30ec4deaab84034917424b011f4341ec7) · `AxiomMath/partial-regularity` · [Lean 4.34.0-rc2](https://github.com/AxiomMath/partial-regularity/blob/90e9fef30ec4deaab84034917424b011f4341ec7/lean-toolchain)
- [Power sums over finite-field polynomial rings](https://github.com/AxiomMath/zeta-h123/tree/67f0d0bb66c95646c247d6d7118629f500d6c464) · `AxiomMath/zeta-h123` · [Lean 4.28.0](https://github.com/AxiomMath/zeta-h123/blob/67f0d0bb66c95646c247d6d7118629f500d6c464/lean-toolchain)
- [Quadratic integer rings](https://github.com/pitmonticone/QuadraticIntegers/tree/205ad5a8b24860b1332a603e5028aa9bf8ebb495) · `pitmonticone/QuadraticIntegers` · [Lean 4.24.0](https://github.com/pitmonticone/QuadraticIntegers/blob/205ad5a8b24860b1332a603e5028aa9bf8ebb495/lean-toolchain)
- [Dedekind zeta functions of totally real fields](https://github.com/AxiomMath/erh-totally-real/tree/c578e9b1b80b7d649bde82eb8f0ff02d176ae301) · `AxiomMath/erh-totally-real` · [Lean 4.36.0](https://github.com/AxiomMath/erh-totally-real/blob/c578e9b1b80b7d649bde82eb8f0ff02d176ae301/lean-toolchain)
- [Dedekind zeta zero-free region](https://github.com/AxiomMath/DedekindZetaZeroFree/tree/15f9d0d31f2336fbc38f8c111e8d3b46e337bfe4) · `AxiomMath/DedekindZetaZeroFree` · [Lean 4.36.0](https://github.com/AxiomMath/DedekindZetaZeroFree/blob/15f9d0d31f2336fbc38f8c111e8d3b46e337bfe4/lean-toolchain)
- [Fermat’s last theorem for odd regular primes](https://github.com/leanprover-community/flt-regular/tree/e66a0cf8a2a9712c414788a98d1020fd8fa52d32) · `leanprover-community/flt-regular` · [Lean 4.37.0-rc1](https://github.com/leanprover-community/flt-regular/blob/e66a0cf8a2a9712c414788a98d1020fd8fa52d32/lean-toolchain)
  - [FLT for odd regular primes](https://github.com/leanprover-community/flt-regular/blob/e66a0cf8a2a9712c414788a98d1020fd8fa52d32/FltRegular/FltRegular.lean#L21) · [Kummer’s lemma](https://github.com/leanprover-community/flt-regular/blob/e66a0cf8a2a9712c414788a98d1020fd8fa52d32/FltRegular/NumberTheory/KummersLemma/KummersLemma.lean#L51)
- [Fermat’s last theorem · Imperial College project](https://github.com/ImperialCollegeLondon/FLT/tree/d8c19373a2800e8c658e5a8aa59d87f565ef30c7) · `ImperialCollegeLondon/FLT` · [Lean 4.36.0](https://github.com/ImperialCollegeLondon/FLT/blob/d8c19373a2800e8c658e5a8aa59d87f565ef30c7/lean-toolchain)
  - [Uniformizer decomposition](https://github.com/ImperialCollegeLondon/FLT/blob/d8c19373a2800e8c658e5a8aa59d87f565ef30c7/FLT/DedekindDomain/AdicValuation.lean#L498) ([Use / 用法](https://github.com/ImperialCollegeLondon/FLT/blob/d8c19373a2800e8c658e5a8aa59d87f565ef30c7/FLT/DedekindDomain/AdicValuation.lean#L525))
- [Uniform sheafy Tate rings](https://github.com/CBirkbeck/uniform-sheafy-tate-domains-lean/tree/2f45865e87d20dd460cc5a14d04850bf03be4570) · `CBirkbeck/uniform-sheafy-tate-domains-lean` · [Lean 4.33.0](https://github.com/CBirkbeck/uniform-sheafy-tate-domains-lean/blob/2f45865e87d20dd460cc5a14d04850bf03be4570/lean-toolchain)

[↑ Top](#overview)

<a name="diophantine"></a>

## Diophantine problems and arithmetic geometry · 丢番图问题与算术几何

- [Analytic ranks of quadratic twists](https://github.com/AxiomMath/AnalyticRankExpDecay/tree/9784152c35f9c219f05f4c332e60add229d07366) · `AxiomMath/AnalyticRankExpDecay` · [Lean 4.36.0](https://github.com/AxiomMath/AnalyticRankExpDecay/blob/9784152c35f9c219f05f4c332e60add229d07366/lean-toolchain)
- [Exceptional cases of the abc conjecture](https://github.com/b-mehta/ABC-Exceptions/tree/d8ace7bbaa232b2b3df40f1cbd8ff4b45eed16d3) · `b-mehta/ABC-Exceptions` · [Lean 4.21.0-rc3](https://github.com/b-mehta/ABC-Exceptions/blob/d8ace7bbaa232b2b3df40f1cbd8ff4b45eed16d3/lean-toolchain)
- [Heights](https://github.com/MichaelStollBayreuth/Heights/tree/0e8e8db4a71b70f6d0404e1dcad326db1404f216) · `MichaelStollBayreuth/Heights` · [Lean 4.34.0](https://github.com/MichaelStollBayreuth/Heights/blob/0e8e8db4a71b70f6d0404e1dcad326db1404f216/lean-toolchain)
- [Legendre’s theorem on ternary quadratic forms](https://github.com/MichaelStollBayreuth/LegendreQF/tree/db812acce46c2c3920ca76abe8b202db2f4caed4) · `MichaelStollBayreuth/LegendreQF` · [Lean 4.34.0](https://github.com/MichaelStollBayreuth/LegendreQF/blob/db812acce46c2c3920ca76abe8b202db2f4caed4/lean-toolchain)
- [Local factors in the Birch–Swinnerton-Dyer conjecture](https://github.com/AxiomMath/BSDTamagawa/tree/5cdbc198a58eea13830614854ab60b7579f78112) · `AxiomMath/BSDTamagawa` · [Lean 4.35.0-rc3](https://github.com/AxiomMath/BSDTamagawa/blob/5cdbc198a58eea13830614854ab60b7579f78112/lean-toolchain)
- [Minimization of hypersurfaces](https://github.com/MichaelStollBayreuth/Weights/tree/73b3ecbedc923944b6f87454c40129ee9886a1a8) · `MichaelStollBayreuth/Weights` · [Lean 4.34.0](https://github.com/MichaelStollBayreuth/Weights/blob/73b3ecbedc923944b6f87454c40129ee9886a1a8/lean-toolchain)
- [Mordell conjecture · Faltings’s theorem](https://github.com/AxiomMath/Mordell/tree/5678849972bbad0fb58362c61b553f413a33c86a) · `AxiomMath/Mordell` · [Lean 4.36.0](https://github.com/AxiomMath/Mordell/blob/5678849972bbad0fb58362c61b553f413a33c86a/lean-toolchain)
  - [Finiteness of rational points for genus ≥ 2](https://github.com/AxiomMath/Mordell/blob/5678849972bbad0fb58362c61b553f413a33c86a/Mordell/MordellConjecture/Curve.lean#L798)
- [Elliptic curves over schemes](https://github.com/kckennylau/EllipticCurve/tree/2b319cc0cc5d7d057c239955a1d127e2da9b5754) · `kckennylau/EllipticCurve` · [Lean 4.25.0-rc2](https://github.com/kckennylau/EllipticCurve/blob/2b319cc0cc5d7d057c239955a1d127e2da9b5754/lean-toolchain)
- [Fermat’s last theorem for exponent three](https://github.com/riccardobrasca/flt3/tree/e7f8239dc11ee1734bdc597131d76fb780bcf3ba) · `riccardobrasca/flt3` · [Lean 4.9.0-rc3](https://github.com/riccardobrasca/flt3/blob/e7f8239dc11ee1734bdc597131d76fb780bcf3ba/lean-toolchain)
- [Fermat’s last theorem · Imperial College project](https://github.com/ImperialCollegeLondon/FLT/tree/d8c19373a2800e8c658e5a8aa59d87f565ef30c7) · `ImperialCollegeLondon/FLT` · [Lean 4.36.0](https://github.com/ImperialCollegeLondon/FLT/blob/d8c19373a2800e8c658e5a8aa59d87f565ef30c7/lean-toolchain)
  - [Frey curve at bad primes](https://github.com/ImperialCollegeLondon/FLT/blob/d8c19373a2800e8c658e5a8aa59d87f565ef30c7/FLT/FreyCurve/Basic.lean#L157)
- [Fermat’s last theorem · research artifact](https://github.com/anthropics/fermats-last-theorem/tree/6e837e75355538c7f80bab5b956861e86c4eacc2) · `anthropics/fermats-last-theorem` · [Lean 4.33.1](https://github.com/anthropics/fermats-last-theorem/blob/6e837e75355538c7f80bab5b956861e86c4eacc2/lean-toolchain)
  - [Fermat’s last theorem](https://github.com/anthropics/fermats-last-theorem/blob/6e837e75355538c7f80bab5b956861e86c4eacc2/Theorems/Thm_fermat_last_theorem.lean#L128)
- [Ramanujan tau values assuming abc](https://github.com/AxiomMath/ramanujan-tau-misses-primes/tree/58669f754852dbd4b7afa061b0272bd93ecf35b4) · `AxiomMath/ramanujan-tau-misses-primes` · [Lean 4.34.0-rc2](https://github.com/AxiomMath/ramanujan-tau-misses-primes/blob/58669f754852dbd4b7afa061b0272bd93ecf35b4/lean-toolchain)

[↑ Top](#overview)

<a name="arithmetic"></a>

## Arithmetic functions and integer sequences · 算术函数与整数序列

- [Collatz convergence for a positive-density subset](https://github.com/AxiomMath/CollatzPositiveDensity/tree/c2e1f71e5ac8f54292d633cda70d23853c4e2c42) · `AxiomMath/CollatzPositiveDensity` · [Lean 4.35.0-rc2](https://github.com/AxiomMath/CollatzPositiveDensity/blob/c2e1f71e5ac8f54292d633cda70d23853c4e2c42/lean-toolchain)
- [Distribution of Euler’s totient ratio](https://github.com/ChironTheCentaur/rh-lab-erdos50/tree/3595520b7202a419e43da31c6bf81e1cabfaf4ee) · `ChironTheCentaur/rh-lab-erdos50` · [Lean 4.35.0](https://github.com/ChironTheCentaur/rh-lab-erdos50/blob/3595520b7202a419e43da31c6bf81e1cabfaf4ee/lean-toolchain)
- [Elementary number theory](https://github.com/hdmkindom/mathmatic_in_elementary_number_th/tree/6e6f806f88733f3d4949db1a03e79fec0d39e135) · `hdmkindom/mathmatic_in_elementary_number_th` · [Lean 4.24.0-rc1](https://github.com/hdmkindom/mathmatic_in_elementary_number_th/blob/6e6f806f88733f3d4949db1a03e79fec0d39e135/lean-toolchain)
- [Erdős 1196 · primitive sets above a threshold](https://github.com/math-inc/Erdos1196/tree/02fba13be7487cc51315f68d8fa7ef277633d3c8) · `math-inc/Erdos1196` · [Lean 4.30.0-rc1](https://github.com/math-inc/Erdos1196/blob/02fba13be7487cc51315f68d8fa7ef277633d3c8/lean-toolchain)
  - [Primitive sets above x](https://github.com/math-inc/Erdos1196/blob/02fba13be7487cc51315f68d8fa7ef277633d3c8/PrimitiveSetsAboveX/Main.lean#L53)
- [Erdős 122 · density and expanding intervals](https://github.com/plasma-ai/erdos-122/tree/547ec707ee8cf5ae2b25e65a25f21d037f961cba) · `plasma-ai/erdos-122` · [Lean 4.36.0](https://github.com/plasma-ai/erdos-122/blob/547ec707ee8cf5ae2b25e65a25f21d037f961cba/lean-toolchain)
  - [Totient function](https://github.com/plasma-ai/erdos-122/blob/547ec707ee8cf5ae2b25e65a25f21d037f961cba/Solution.lean#L51)
- [Erdős 406 · 3-adic density bounds](https://github.com/aimer-qz/erdos-406-lean4-certified/tree/d3231dbb58809b20b56045071205d24eb23cdcd0) · `aimer-qz/erdos-406-lean4-certified` · [Lean 4.36.0](https://github.com/aimer-qz/erdos-406-lean4-certified/blob/d3231dbb58809b20b56045071205d24eb23cdcd0/lean-toolchain)
- [Erdős 408 · iterated totient heights](https://github.com/plasma-ai/erdos-408/tree/8ff35f2226e581306b082f30f383afe92e04b4a2) · `plasma-ai/erdos-408` · [Lean 4.35.0-rc3](https://github.com/plasma-ai/erdos-408/blob/8ff35f2226e581306b082f30f383afe92e04b4a2/lean-toolchain)
  - [Normal order](https://github.com/plasma-ai/erdos-408/blob/8ff35f2226e581306b082f30f383afe92e04b4a2/Solution.lean#L33)
- [Erdős 420 · partial results on shifted factorials](https://github.com/plasma-ai/erdos-420/tree/4d5c933913a044528b77d2b6388c67c46059a1a5) · `plasma-ai/erdos-420` · [Lean 4.35.0-rc4](https://github.com/plasma-ai/erdos-420/blob/4d5c933913a044528b77d2b6388c67c46059a1a5/lean-toolchain)
  - [Part III](https://github.com/plasma-ai/erdos-420/blob/4d5c933913a044528b77d2b6388c67c46059a1a5/Solution.lean#L16)
- [Erdős 535 · equal pairwise gcds](https://github.com/plasma-ai/erdos-535/tree/f71f5b894d008b4ddafe13754b350b7fb3417692) · `plasma-ai/erdos-535` · [Lean 4.35.0](https://github.com/plasma-ai/erdos-535/blob/f71f5b894d008b4ddafe13754b350b7fb3417692/lean-toolchain)
  - [GCD bound](https://github.com/plasma-ai/erdos-535/blob/f71f5b894d008b4ddafe13754b350b7fb3417692/Solution.lean#L37)
- [Erdős 940 · partial results on powerful numbers](https://github.com/plasma-ai/erdos-940/tree/6d128b549419a310068082badb5079e85a8ec8c7) · `plasma-ai/erdos-940` · [Lean 4.35.0-rc4](https://github.com/plasma-ai/erdos-940/blob/6d128b549419a310068082badb5079e85a8ec8c7/lean-toolchain)
  - [Cubic case](https://github.com/plasma-ai/erdos-940/blob/6d128b549419a310068082badb5079e85a8ec8c7/Solution.lean#L16)
- [Number theory atlas](https://github.com/CBirkbeck/AINTLIB/tree/a302aeacd86053f9d5f991fbbf664e1cc1051d08) · `CBirkbeck/AINTLIB` · [Lean 4.35.0-rc1](https://github.com/CBirkbeck/AINTLIB/blob/a302aeacd86053f9d5f991fbbf664e1cc1051d08/lean-toolchain)
- [Square-free digit walks](https://github.com/AxiomMath/dead-ends/tree/80fc9124841a1f37a167d227d00780479d04f701) · `AxiomMath/dead-ends` · [Lean 4.26.0](https://github.com/AxiomMath/dead-ends/blob/80fc9124841a1f37a167d227d00780479d04f701/lean-toolchain)
- [Erdős 870 · additive bases without minimal subbases](https://github.com/davidturturean/erdos-870/tree/a732dee4fbbef41e8a300aef264a3bc1bf505862) · `davidturturean/erdos-870` · [Lean 4.30.0-rc2](https://github.com/davidturturean/erdos-870/blob/a732dee4fbbef41e8a300aef264a3bc1bf505862/lean-toolchain)
- [Furstenberg–Sárközy lower bounds](https://github.com/JD-Jones-ASES/fs-formal/tree/4e796565301b1425c53e807a6edf408535b2e922) · `JD-Jones-ASES/fs-formal` · [Lean 4.33.0](https://github.com/JD-Jones-ASES/fs-formal/blob/4e796565301b1425c53e807a6edf408535b2e922/lean-toolchain)
- [Selberg sieve](https://github.com/amellendijk/selberg-sieve4/tree/64530a38a1e7e32357e1be8462dbfce5e445919a) · `amellendijk/selberg-sieve4` · [Lean 4.7.0-rc2](https://github.com/amellendijk/selberg-sieve4/blob/64530a38a1e7e32357e1be8462dbfce5e445919a/lean-toolchain)
- [Square-difference-free sets](https://github.com/JD-Jones-ASES/ns-lean/tree/035e9b0c147630e35631e4401433660f695d1fba) · `JD-Jones-ASES/ns-lean` · [Lean 4.33.0](https://github.com/JD-Jones-ASES/ns-lean/blob/035e9b0c147630e35631e4401433660f695d1fba/lean-toolchain)

[↑ Top](#overview)

<a name="irrationality"></a>

## Irrationality and transcendence · 无理性与超越数

- [Irrationality of ζ(3)](https://github.com/ahhwuhu/zeta_3_irrational/tree/e8785315a01c8fbcddaa0fc03b3c8b29a61bc1f1) · `ahhwuhu/zeta_3_irrational` · [Lean 4.18.0](https://github.com/ahhwuhu/zeta_3_irrational/blob/e8785315a01c8fbcddaa0fc03b3c8b29a61bc1f1/lean-toolchain)
- [Irrationality of ζ(5)](https://github.com/AxiomMath/Zeta5Irrational/tree/ac05f15d9eb58a190361f7461e794f539db041ff) · `AxiomMath/Zeta5Irrational` · [Lean 4.35.0-rc2](https://github.com/AxiomMath/Zeta5Irrational/blob/ac05f15d9eb58a190361f7461e794f539db041ff/lean-toolchain)
- [Irrationality of ζ(5) · project](https://github.com/mo271/Zeta5/tree/7fe736760f4b96bfdb4334b68e3b3124ecbe10b0) · `mo271/Zeta5` · [Lean 4.34.0-rc1](https://github.com/mo271/Zeta5/blob/7fe736760f4b96bfdb4334b68e3b3124ecbe10b0/lean-toolchain)
- [Transcendence of π](https://github.com/samuelborza/IsTranscendentalPi/tree/40049d2c1f66846a19e7300ab7c7746c369dea12) · `samuelborza/IsTranscendentalPi` · [Lean 4.30.0-rc2](https://github.com/samuelborza/IsTranscendentalPi/blob/40049d2c1f66846a19e7300ab7c7746c369dea12/lean-toolchain)

[↑ Top](#overview)

<a name="exponential-sums"></a>

## Exponential sums · 指数和

- [Exponent pairs](https://github.com/teorth/expdb/tree/b6152785cc500eb1cb893d6799883d1f5aaff41b) · `teorth/expdb` · [Lean 4.32.0](https://github.com/teorth/expdb/blob/b6152785cc500eb1cb893d6799883d1f5aaff41b/lean-toolchain)
- [Bombieri–Vinogradov theorem](https://github.com/amellendijk/lean-bombieri-vinogradov/tree/74b68e7cde98ee68fc3764cb5f5cbc5278a7cb82) · `amellendijk/lean-bombieri-vinogradov` · [Lean 4.35.0](https://github.com/amellendijk/lean-bombieri-vinogradov/blob/74b68e7cde98ee68fc3764cb5f5cbc5278a7cb82/lean-toolchain)

[↑ Top](#overview)
