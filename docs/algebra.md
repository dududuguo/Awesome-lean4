<!-- Generated from topics.json and data/*.json with python code/awesome.py --readme -->
<a name="overview"></a>

# Algebra and algebraic geometry · 代数与代数几何

[All subjects](../README.md) · [中文目录](../README_zh.md) · [By team](teams.md) · [使用说明 / Guide](usage.md)

[Submit a project / 提交项目](../CONTRIBUTING.md) · [data/algebra.json](../data/algebra.json)

- [Group theory · 群论](#groups) (16)
- [Rings and fields · 环与域](#rings) (12)
- [Polynomials and computational algebra · 多项式与计算代数](#polynomial) (18)
- [Linear algebra and tensors · 线性代数与张量](#linear) (9)
- [Lie theory and representations · 李代数与表示论](#lie) (5)
- [Cluster algebras · 簇代数](#cluster) (2)
- [Schemes and cohomology · 概形与上同调](#schemes) (12)
- [Varieties and birational geometry · 代数簇与双有理几何](#birational) (13)
- [Derived categories and stability · 导出范畴与稳定性](#stability) (3)

<a name="groups"></a>

## Group theory · 群论

- [Bruhat–Tits trees](https://github.com/chrisflav/bruhat-tits/tree/1d61dd553feb2d1ed35c249298304b818765779c) · `chrisflav/bruhat-tits` · [Lean 4.19.0](https://github.com/chrisflav/bruhat-tits/blob/1d61dd553feb2d1ed35c249298304b818765779c/lean-toolchain)
- [Classification of finite simple groups](https://github.com/AxiomMath/CFSG/tree/b74053fde8c09f763d5537cedc5270ef8a8676b0) · `AxiomMath/CFSG` · [Lean 4.36.0](https://github.com/AxiomMath/CFSG/blob/b74053fde8c09f763d5537cedc5270ef8a8676b0/lean-toolchain)
- [Coxeter groups](https://github.com/mlyean/lean-coxeter/tree/ae339424b90893fa98dda03eda0bec90b3ce11a0) · `mlyean/lean-coxeter` · [Lean 4.34.1](https://github.com/mlyean/lean-coxeter/blob/ae339424b90893fa98dda03eda0bec90b3ce11a0/lean-toolchain)
- [Erdős 1162 · counting subgroups of symmetric groups](https://github.com/plasma-ai/erdos-1162/tree/3b317e2b53f2756ac7e71c7362c9539701a3433a) · `plasma-ai/erdos-1162` · [Lean 4.35.0](https://github.com/plasma-ai/erdos-1162/blob/3b317e2b53f2756ac7e71c7362c9539701a3433a/lean-toolchain)
  - [Gaussian law](https://github.com/plasma-ai/erdos-1162/blob/3b317e2b53f2756ac7e71c7362c9539701a3433a/Solution.lean#L27)
- [Erdős 1163 · distribution of subgroup orders](https://github.com/plasma-ai/erdos-1163/tree/cc43b3d42b4a810fa753dc41c6f83b803ee8758b) · `plasma-ai/erdos-1163` · [Lean 4.35.0](https://github.com/plasma-ai/erdos-1163/blob/cc43b3d42b4a810fa753dc41c6f83b803ee8758b/lean-toolchain)
  - [Prime factors](https://github.com/plasma-ai/erdos-1163/blob/cc43b3d42b4a810fa753dc41c6f83b803ee8758b/Solution.lean#L30)
- [Feit–Thompson odd order theorem and finite groups](https://github.com/yawara/odd-order/tree/7a412eae81e9510a684fd8c180cf1fbd47b8d00d) · `yawara/odd-order` · [Lean 4.34.1](https://github.com/yawara/odd-order/blob/7a412eae81e9510a684fd8c180cf1fbd47b8d00d/lean-toolchain)
- [Finite simple group classification · in progress](https://github.com/Qiuzhen-CFSG/CFSG/tree/0c6635528a02dd46f2e93e2ade0c4ac647ad1eb7) · `Qiuzhen-CFSG/CFSG` · [Lean 4.33.0](https://github.com/Qiuzhen-CFSG/CFSG/blob/0c6635528a02dd46f2e93e2ade0c4ac647ad1eb7/lean-toolchain)
- [Group approximation](https://github.com/SauersML/group-approximation/tree/5419db01a0fe34cba3995e77a3e9350edfa7ec3e) · `SauersML/group-approximation` · [Lean 4.32.0](https://github.com/SauersML/group-approximation/blob/5419db01a0fe34cba3995e77a3e9350edfa7ec3e/lean-toolchain)
- [Groups of order pq](https://github.com/wupr/order-p-q/tree/9a814a2a37e21b7ba7562dc8e10a51f1b131224d) · `wupr/order-p-q` · [Lean 4.15.0](https://github.com/wupr/order-p-q/blob/9a814a2a37e21b7ba7562dc8e10a51f1b131224d/lean-toolchain)
- [Two generators for finite simple groups](https://github.com/AxiomMath/CFSGCorollary/tree/22c642fc61d6a010107d71559357365cfc4459cf) · `AxiomMath/CFSGCorollary` · [Lean 4.36.0](https://github.com/AxiomMath/CFSGCorollary/blob/22c642fc61d6a010107d71559357365cfc4459cf/lean-toolchain)
- [Zero-free columns in character tables](https://github.com/AxiomMath/ZeroFree/tree/d719172338c6209df17d13aef481ff1181892afc) · `AxiomMath/ZeroFree` · [Lean 4.36.0](https://github.com/AxiomMath/ZeroFree/blob/d719172338c6209df17d13aef481ff1181892afc/lean-toolchain)
- [Even-exponent dihedral monotonicity](https://github.com/AxiomMath/EvenExponentDihedralMonotonicity/tree/0e8be7a5defa372f2d223007b281f676a87302b8) · `AxiomMath/EvenExponentDihedralMonotonicity` · [Lean 4.33.0](https://github.com/AxiomMath/EvenExponentDihedralMonotonicity/blob/0e8be7a5defa372f2d223007b281f676a87302b8/lean-toolchain)
- [Frucht’s theorem](https://github.com/znssong/Frucht/tree/458c314dcd53131a72d4e1c048cf7853fa0bbfef) · `znssong/Frucht` · [Lean 4.29.0-rc4](https://github.com/znssong/Frucht/blob/458c314dcd53131a72d4e1c048cf7853fa0bbfef/lean-toolchain)
- [Pólya enumeration](https://github.com/Luka-O/polya-enumeration-theorem/tree/027611ac628679716ac1fbd6135dd8d59e63be40) · `Luka-O/polya-enumeration-theorem` · [Lean 4.14.0-rc2](https://github.com/Luka-O/polya-enumeration-theorem/blob/027611ac628679716ac1fbd6135dd8d59e63be40/lean-toolchain)
- [Single-qudit Clifford group](https://github.com/marozols/clifford-project/tree/b2d42aefdeef5bcc5f120598fea548fc9cf63e3c) · `marozols/clifford-project` · [Lean 4.31.0](https://github.com/marozols/clifford-project/blob/b2d42aefdeef5bcc5f120598fea548fc9cf63e3c/lean-toolchain)
- [Spin point groups](https://github.com/tsurumi-yizhou/SPG/tree/6d0405cb7c1e0dea38694ed1f6665d7c937aff96) · `tsurumi-yizhou/SPG` · [Lean 4.29.0-rc4](https://github.com/tsurumi-yizhou/SPG/blob/6d0405cb7c1e0dea38694ed1f6665d7c937aff96/lean-toolchain)

[↑ Top](#overview)

<a name="rings"></a>

## Rings and fields · 环与域

- [Algebra library](https://github.com/fgdorais/algebra4/tree/0e8c02c857f30cd10a8d13f1f588c340ddcc3110) · `fgdorais/algebra4` · [Lean 4.29.0-rc3](https://github.com/fgdorais/algebra4/blob/0e8c02c857f30cd10a8d13f1f588c340ddcc3110/lean-toolchain)
- [Artin–Wedderburn theorem](https://github.com/JobPetrovcic/ArtinWedderburn/tree/d8b958698512756156baf3117a93a643a2642752) · `JobPetrovcic/ArtinWedderburn` · [Lean 4.14.0-rc2](https://github.com/JobPetrovcic/ArtinWedderburn/blob/d8b958698512756156baf3117a93a643a2642752/lean-toolchain)
- [Brauer groups](https://github.com/Whysoserioushah/BrauerGroup/tree/4a76382448b76d7ef3a4cab9bf4d83e08d79feaa) · `Whysoserioushah/BrauerGroup` · [Lean 4.35.0-rc1](https://github.com/Whysoserioushah/BrauerGroup/blob/4a76382448b76d7ef3a4cab9bf4d83e08d79feaa/lean-toolchain)
- [Equational theories of magmas](https://github.com/teorth/equational_theories/tree/6f6814bdea928079dafad061ee84ca65c7746791) · `teorth/equational_theories` · [Lean 4.29.1](https://github.com/teorth/equational_theories/blob/6f6814bdea928079dafad061ee84ca65c7746791/lean-toolchain)
- [Kaplansky’s unique factorization criterion](https://github.com/riccardobrasca/kaplanski4/tree/0989e6dc65081ab46709aac8a204a65f58ff52ee) · `riccardobrasca/kaplanski4` · [Lean 4.26.0-rc1](https://github.com/riccardobrasca/kaplanski4/blob/0989e6dc65081ab46709aac8a204a65f58ff52ee/lean-toolchain)
- [Real closed fields](https://github.com/artie2000/real_closed_field/tree/42ddc48f459c4953e48754f5a510227dd2b43731) · `artie2000/real_closed_field` · [Lean 4.36.0-rc2](https://github.com/artie2000/real_closed_field/blob/42ddc48f459c4953e48754f5a510227dd2b43731/lean-toolchain)
- [Spherical completeness](https://github.com/YijunYuan/SphericalCompleteness/tree/ae4812d413c7151b505d592eeffd9925fc25d889) · `YijunYuan/SphericalCompleteness` · [Lean 4.33.0](https://github.com/YijunYuan/SphericalCompleteness/blob/ae4812d413c7151b505d592eeffd9925fc25d889/lean-toolchain)
- [Uniform sheafy Tate rings](https://github.com/CBirkbeck/uniform-sheafy-tate-domains-lean/tree/2f45865e87d20dd460cc5a14d04850bf03be4570) · `CBirkbeck/uniform-sheafy-tate-domains-lean` · [Lean 4.33.0](https://github.com/CBirkbeck/uniform-sheafy-tate-domains-lean/blob/2f45865e87d20dd460cc5a14d04850bf03be4570/lean-toolchain)
- [Weakly quasi-complete Noetherian local rings · Archon](https://github.com/frenzymath/Anderson-Conjecture/tree/b8bd37b72ced46bb2d52fef583b8656a29019d3c) · `frenzymath/Anderson-Conjecture` · [Lean 4.29.0-rc8](https://github.com/frenzymath/Anderson-Conjecture/blob/b8bd37b72ced46bb2d52fef583b8656a29019d3c/lean-toolchain)
- [Computable polynomials](https://github.com/Verified-zkEVM/CompPoly/tree/ab99722d732540d50314d07589c202266ed0b845) · `Verified-zkEVM/CompPoly` · [Lean 4.36.0](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/lean-toolchain)
- [Gröbner bases](https://github.com/WuProver/groebner_proj/tree/5ae0d42ebd6d9abd129c19c1e3720418eb590246) · `WuProver/groebner_proj` · [Lean 4.34.1](https://github.com/WuProver/groebner_proj/blob/5ae0d42ebd6d9abd129c19c1e3720418eb590246/lean-toolchain)
- [Quadratic integer rings](https://github.com/pitmonticone/QuadraticIntegers/tree/205ad5a8b24860b1332a603e5028aa9bf8ebb495) · `pitmonticone/QuadraticIntegers` · [Lean 4.24.0](https://github.com/pitmonticone/QuadraticIntegers/blob/205ad5a8b24860b1332a603e5028aa9bf8ebb495/lean-toolchain)

[↑ Top](#overview)

<a name="polynomial"></a>

## Polynomials and computational algebra · 多项式与计算代数

- [Alpöge’s counterexample to the Jacobian conjecture · verification and structure theory](https://github.com/alerad/alpoge-lean/tree/b8eec94711a9b73151929b78cbd7cb999a008590) · `alerad/alpoge-lean` · [Lean 4.32.0](https://github.com/alerad/alpoge-lean/blob/b8eec94711a9b73151929b78cbd7cb999a008590/lean-toolchain)
  - [The map is not injective](https://github.com/alerad/alpoge-lean/blob/b8eec94711a9b73151929b78cbd7cb999a008590/Alpoge/Basic.lean#L141)
- [Computable polynomials](https://github.com/Verified-zkEVM/CompPoly/tree/ab99722d732540d50314d07589c202266ed0b845) · `Verified-zkEVM/CompPoly` · [Lean 4.36.0](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/lean-toolchain)
- [Computational algebra](https://github.com/leanprover/hex/tree/d3dc6a9eb4c4bb03bbed7c2a716425d7261e83a3) · `leanprover/hex` · [Lean 4.37.0-rc2](https://github.com/leanprover/hex/blob/d3dc6a9eb4c4bb03bbed7c2a716425d7261e83a3/lean-toolchain)
- [Dixmier to Jacobian implication](https://github.com/zblore/fc-dixmier-jacobian/tree/14d09da17dc21fa0a5532b3153ef50a3b87fe4a8) · `zblore/fc-dixmier-jacobian` · [Lean 4.35.0-rc3](https://github.com/zblore/fc-dixmier-jacobian/blob/14d09da17dc21fa0a5532b3153ef50a3b87fe4a8/lean-toolchain)
- [From the Jacobian conjecture to the Poisson conjecture](https://github.com/zblore/fc-jacobian-poisson/tree/e395ab52d16b1c26b354daecf0c62b361f01c7a8) · `zblore/fc-jacobian-poisson` · [Lean 4.35.0-rc3](https://github.com/zblore/fc-jacobian-poisson/blob/e395ab52d16b1c26b354daecf0c62b361f01c7a8/lean-toolchain)
- [Gröbner bases](https://github.com/WuProver/groebner_proj/tree/5ae0d42ebd6d9abd129c19c1e3720418eb590246) · `WuProver/groebner_proj` · [Lean 4.34.1](https://github.com/WuProver/groebner_proj/blob/5ae0d42ebd6d9abd129c19c1e3720418eb590246/lean-toolchain)
- [Jacobian conjecture counterexample over every field · after Alpöge](https://github.com/deancureton/jacobian/tree/0d4a9212d874226ad81ce5a926becddfa94e6a88) · `deancureton/jacobian` · [Lean 4.33.0-rc1](https://github.com/deancureton/jacobian/blob/0d4a9212d874226ad81ce5a926becddfa94e6a88/lean-toolchain)
  - [Counterexample in every characteristic](https://github.com/deancureton/jacobian/blob/0d4a9212d874226ad81ce5a926becddfa94e6a88/Jacobian/Counterexample.lean#L141)
- [LLL lattice reduction](https://github.com/leanprover/hex-lll/tree/ca30af2c6d5d846327a66268b8258b780dde5a91) · `leanprover/hex-lll` · [Lean 4.34.0-rc2](https://github.com/leanprover/hex-lll/blob/ca30af2c6d5d846327a66268b8258b780dde5a91/lean-toolchain)
- [Monomial orders and polynomial arithmetic](https://github.com/WuProver/MonomialOrderedPolynomial/tree/395c5f73357e6f8a377c97108ae8eb2123c4bfe1) · `WuProver/MonomialOrderedPolynomial` · [Lean 4.29.0-rc8](https://github.com/WuProver/MonomialOrderedPolynomial/blob/395c5f73357e6f8a377c97108ae8eb2123c4bfe1/lean-toolchain)
- [Syzygies of numerical semigroups](https://github.com/AxiomMath/fel-polynomial/tree/0d2b549fc6c999c22628b37d4c5fca05ab5baa8d) · `AxiomMath/fel-polynomial` · [Lean 4.34.0-rc2](https://github.com/AxiomMath/fel-polynomial/blob/0d2b549fc6c999c22628b37d4c5fca05ab5baa8d/lean-toolchain)
- [Two-dimensional Jacobian conjecture up to degree 404 in characteristic zero](https://github.com/siqiliu-tsinghua/jc2/tree/330c2d843f7b4c6dbb2273a6e330c236340a276d) · `siqiliu-tsinghua/jc2` · [Lean 4.35.0](https://github.com/siqiliu-tsinghua/jc2/blob/330c2d843f7b4c6dbb2273a6e330c236340a276d/lean-toolchain)
- [Algebraic numbers and number field arithmetic](https://github.com/leanprover/hex-number-field/tree/02723e08f9f2f343f51e27ae2a796304154bf0e9) · `leanprover/hex-number-field` · [Lean 4.35.0](https://github.com/leanprover/hex-number-field/blob/02723e08f9f2f343f51e27ae2a796304154bf0e9/lean-toolchain)
- [Arithmetic circuit lower bounds for VP and VNP](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b/vp-vnp) · `anthropics/formal-math` · [Lean 4.33.1](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/vp-vnp/lean-toolchain)
- [Bombieri–Lang, Faltings cosets and Szpiro over number fields · Levent Alpöge et al. (mirror)](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05) · `Deicyde/alpoge-dec14` · [Lean 4.34.1](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/lean-toolchain)
  - [Fueter–Pólya over ℚ](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/FueterPolyaConjectureProvedB.lean#L198) ([Use / 用法](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/FueterPolyaConjectureProvedB.lean#L202))
- [Effective Mordell, recurrence sequences and sum–product bounds · Levent Alpöge et al. (mirror)](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03) · `Deicyde/alpoge-dec14` · [Lean 4.34.1](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/lean-toolchain)
  - [Explicit Fueter–Pólya](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/FueterPolyaExplicitProved.lean#L11)
- [Fueter–Pólya, polynomial values and Serre uniformity over ℚ · Levent Alpöge et al. (mirror)](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-07) · `Deicyde/alpoge-dec14` · [Lean 4.34.1](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-07/lean-toolchain)
  - [Fueter–Pólya over the integers](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-07/src/Statements/FueterPolyaConjectureProvedA.lean#L19) · [Few polynomial values](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-07/src/Statements/PolynomialValuesProvedA.lean#L17) · [Polynomial packing in sectors](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-07/src/Statements/PolynomialValuesProvedB.lean#L16)
- [Lattice problems and lattice-based cryptography](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b/lattices) · `anthropics/formal-math` · [Lean 4.34.1](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/lattices/lean-toolchain)
- [Ternary polynomial relations and cusp form periods](https://github.com/AxiomMath/TernaryPoly/tree/28679d7cad438a91a732422d4ab1b184ae17e532) · `AxiomMath/TernaryPoly` · [Lean 4.35.0-rc3](https://github.com/AxiomMath/TernaryPoly/blob/28679d7cad438a91a732422d4ab1b184ae17e532/lean-toolchain)

[↑ Top](#overview)

<a name="linear"></a>

## Linear algebra and tensors · 线性代数与张量

- [Matrix identities and inequalities](https://github.com/eric-wieser/lean-matrix-cookbook/tree/99ecc4bdd02f6529468043af870b03121060eee0) · `eric-wieser/lean-matrix-cookbook` · [Lean 4.35.0](https://github.com/eric-wieser/lean-matrix-cookbook/blob/99ecc4bdd02f6529468043af870b03121060eee0/lean-toolchain)
- [Tensor operations](https://github.com/leanprover/TensorLib/tree/37a8d1e31186b6bac621a3ccea91b733a3d82e8d) · `leanprover/TensorLib` · [Lean 4.35.0](https://github.com/leanprover/TensorLib/blob/37a8d1e31186b6bac621a3ccea91b733a3d82e8d/lean-toolchain)
- [FRI protocol and linear algebra](https://github.com/math-inc/ZkLinalg/tree/ba8d295cd7f142957768e9364a6fb3536c97c69c) · `math-inc/ZkLinalg` · [Lean 4.24.0](https://github.com/math-inc/ZkLinalg/blob/ba8d295cd7f142957768e9364a6fb3536c97c69c/lean-toolchain)
- [LLL lattice reduction](https://github.com/leanprover/hex-lll/tree/ca30af2c6d5d846327a66268b8258b780dde5a91) · `leanprover/hex-lll` · [Lean 4.34.0-rc2](https://github.com/leanprover/hex-lll/blob/ca30af2c6d5d846327a66268b8258b780dde5a91/lean-toolchain)
- [Matrix multiplication over rings](https://github.com/selanavot/omega_le_nine_quarters_all_rings/tree/00976b9efed79b4c01ea42565b0832f491ccae75) · `selanavot/omega_le_nine_quarters_all_rings` · [Lean 4.35.0-rc3](https://github.com/selanavot/omega_le_nine_quarters_all_rings/blob/00976b9efed79b4c01ea42565b0832f491ccae75/lean-toolchain)
- [Perron–Frobenius and positive operators](https://github.com/mrdouglasny/spectral-positivity/tree/9af3c3a7d9146c92a0ecae5ad269848bd4c25fca) · `mrdouglasny/spectral-positivity` · [Lean 4.30.0](https://github.com/mrdouglasny/spectral-positivity/blob/9af3c3a7d9146c92a0ecae5ad269848bd4c25fca/lean-toolchain)
- [SIC-POVMs exist in every positive finite dimension](https://github.com/marozols/SIC-existence/tree/91e3a438beb8dd4f580fd56195479981f0db49bd) · `marozols/SIC-existence` · [Lean 4.34.1](https://github.com/marozols/SIC-existence/blob/91e3a438beb8dd4f580fd56195479981f0db49bd/lean-toolchain)
- [Spectral theorem](https://github.com/oliver-butterley/SpectralThm/tree/648dbb54a43bc14774d7e51b496ef38df00b7b5c) · `oliver-butterley/SpectralThm` · [Lean 4.37.0-rc1](https://github.com/oliver-butterley/SpectralThm/blob/648dbb54a43bc14774d7e51b496ef38df00b7b5c/lean-toolchain)
- [Tensor networks and matrix product states](https://github.com/LionSR/TNLean/tree/7e6de295be4ba18b89d8118b8fdb298b52eb9c3b) · `LionSR/TNLean` · [Lean 4.37.0-rc2](https://github.com/LionSR/TNLean/blob/7e6de295be4ba18b89d8118b8fdb298b52eb9c3b/lean-toolchain)

[↑ Top](#overview)

<a name="lie"></a>

## Lie theory and representations · 李代数与表示论

- [Property F and weak integrality of modular tensor categories](https://github.com/project-numina/mtc/tree/6f02d2142abf718232756a3f079c8c59e44e768e) · `project-numina/mtc` · [Lean 4.35.0](https://github.com/project-numina/mtc/blob/6f02d2142abf718232756a3f079c8c59e44e768e/lean-toolchain)
- [Solvable Lie algebras in dimensions up to three](https://github.com/LieLean/LowDimSolvClassification/tree/3c0efe0b3f84f3960c469a84c76fb71162a5d4d5) · `LieLean/LowDimSolvClassification` · [Lean 4.19.0](https://github.com/LieLean/LowDimSolvClassification/blob/3c0efe0b3f84f3960c469a84c76fb71162a5d4d5/lean-toolchain)
- [Virasoro algebra and Witt algebra cohomology](https://github.com/kkytola/VirasoroProject/tree/555a9096c259b1608016b10d1d7b5e3bbc8d2477) · `kkytola/VirasoroProject` · [Lean 4.27.0-rc1](https://github.com/kkytola/VirasoroProject/blob/555a9096c259b1608016b10d1d7b5e3bbc8d2477/lean-toolchain)
- [Coxeter groups](https://github.com/mlyean/lean-coxeter/tree/ae339424b90893fa98dda03eda0bec90b3ce11a0) · `mlyean/lean-coxeter` · [Lean 4.34.1](https://github.com/mlyean/lean-coxeter/blob/ae339424b90893fa98dda03eda0bec90b3ce11a0/lean-toolchain)
- [Zero-free columns in character tables](https://github.com/AxiomMath/ZeroFree/tree/d719172338c6209df17d13aef481ff1181892afc) · `AxiomMath/ZeroFree` · [Lean 4.36.0](https://github.com/AxiomMath/ZeroFree/blob/d719172338c6209df17d13aef481ff1181892afc/lean-toolchain)

[↑ Top](#overview)

<a name="cluster"></a>

## Cluster algebras · 簇代数

- [Cluster algebras](https://github.com/AxiomMath/ClusterAlgebras/tree/c597eceb9b394614005208ea9c62fd4cfff7b589) · `AxiomMath/ClusterAlgebras` · [Lean 4.35.0](https://github.com/AxiomMath/ClusterAlgebras/blob/c597eceb9b394614005208ea9c62fd4cfff7b589/lean-toolchain)
- [Coxeter frieze patterns](https://github.com/Antoine-dSG/frieze_patterns/tree/4e921473387f925942f0b95f3853c59b33670282) · `Antoine-dSG/frieze_patterns` · [Lean 4.10.0-rc2](https://github.com/Antoine-dSG/frieze_patterns/blob/4e921473387f925942f0b95f3853c59b33670282/lean-toolchain)

[↑ Top](#overview)

<a name="schemes"></a>

## Schemes and cohomology · 概形与上同调

- [Algebraic geometry](https://github.com/a-dangelo/Lean-AG/tree/35d2ef18d5c2b3800312c1b3e2c67d176a19e6fd) · `a-dangelo/Lean-AG` · [Lean 4.24.0](https://github.com/a-dangelo/Lean-AG/blob/35d2ef18d5c2b3800312c1b3e2c67d176a19e6fd/lean-toolchain)
- [Condensed mathematics, gaseous rings and light solid modules](https://github.com/OurGoldbachProofs/condensed-analytic-lean/tree/d3a30f9f5a2b36d308cc85914b2d0c263a2e89fd) · `OurGoldbachProofs/condensed-analytic-lean` · [Lean 4.36.0](https://github.com/OurGoldbachProofs/condensed-analytic-lean/blob/d3a30f9f5a2b36d308cc85914b2d0c263a2e89fd/lean-toolchain)
- [Elliptic curves over schemes](https://github.com/kckennylau/EllipticCurve/tree/2b319cc0cc5d7d057c239955a1d127e2da9b5754) · `kckennylau/EllipticCurve` · [Lean 4.25.0-rc2](https://github.com/kckennylau/EllipticCurve/blob/2b319cc0cc5d7d057c239955a1d127e2da9b5754/lean-toolchain)
- [Local complex analytic geometry and the Nullstellensatz](https://github.com/BochaoKong/nullstellensatz/tree/029697242294aea7989bf5d391199696a43490df) · `BochaoKong/nullstellensatz` · [Lean 4.32.0](https://github.com/BochaoKong/nullstellensatz/blob/029697242294aea7989bf5d391199696a43490df/lean-toolchain)
- [Proétale cohomology](https://github.com/chrisflav/proetale/tree/c815a07678fc5937809e6d4c8af78a107b064056) · `chrisflav/proetale` · [Lean 4.30.0](https://github.com/chrisflav/proetale/blob/c815a07678fc5937809e6d4c8af78a107b064056/lean-toolchain)
- [Stacks Project in Lean](https://github.com/AxiomMath/Stacks/tree/0fda22615cc667db43a1f335ab21abba659c976e) · `AxiomMath/Stacks` · [Lean 4.37.0-rc1](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/lean-toolchain)
- [Weil conjectures](https://github.com/AxiomMath/Weil/tree/27cdb2049be62ee2911429b47f54774078450e32) · `AxiomMath/Weil` · [Lean 4.34.0-rc2](https://github.com/AxiomMath/Weil/blob/27cdb2049be62ee2911429b47f54774078450e32/lean-toolchain)
- [Harder–Narasimhan theory](https://github.com/YijunYuan/HarderNarasimhan/tree/20220e90b72c81d0c9008a96bf6735526cb2eaff) · `YijunYuan/HarderNarasimhan` · [Lean 4.31.0](https://github.com/YijunYuan/HarderNarasimhan/blob/20220e90b72c81d0c9008a96bf6735526cb2eaff/lean-toolchain)
- [Mordell conjecture · Faltings’s theorem](https://github.com/AxiomMath/Mordell/tree/5678849972bbad0fb58362c61b553f413a33c86a) · `AxiomMath/Mordell` · [Lean 4.36.0](https://github.com/AxiomMath/Mordell/blob/5678849972bbad0fb58362c61b553f413a33c86a/lean-toolchain)
  - [Finiteness of rational points for genus ≥ 2](https://github.com/AxiomMath/Mordell/blob/5678849972bbad0fb58362c61b553f413a33c86a/Mordell/MordellConjecture/Curve.lean#L798)
- [OpenAI mathematics · selected papers in Lean](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI) · `openai/math` · [Lean 4.34.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/lean-toolchain)
  - [Tate conjecture for divisors on surfaces over finite fields, ℚ_ℓ coefficients](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/AlgebraicGeometry/FunctionFieldBSD/Comparator.lean#L57) · [Tate conjecture for divisors on surfaces over finite fields, ℤ_ℓ coefficients](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/AlgebraicGeometry/FunctionFieldBSD/Comparator.lean#L70)
- [Resolution of singularities in characteristic zero](https://github.com/resolutionorg/hironaka/tree/044d89c9455859446fc5e986667319f910e15f4b) · `resolutionorg/hironaka` · [Lean 4.35.0](https://github.com/resolutionorg/hironaka/blob/044d89c9455859446fc5e986667319f910e15f4b/lean-toolchain)
- [Riemann hypothesis for curves over finite fields](https://github.com/math-inc/RiemannHypothesisCurves/tree/c99880dff2a087d59147ab832074379ac28f7e68) · `math-inc/RiemannHypothesisCurves` · [Lean 4.26.0-rc2](https://github.com/math-inc/RiemannHypothesisCurves/blob/c99880dff2a087d59147ab832074379ac28f7e68/lean-toolchain)

[↑ Top](#overview)

<a name="birational"></a>

## Varieties and birational geometry · 代数簇与双有理几何

- [Minimal model program through dimension four](https://github.com/AxiomMath/MMP/tree/53e5ba1a99cff54a19cae10b910942ef991710e2) · `AxiomMath/MMP` · [Lean 4.36.0](https://github.com/AxiomMath/MMP/blob/53e5ba1a99cff54a19cae10b910942ef991710e2/lean-toolchain)
  - [Fourfold program termination](https://github.com/AxiomMath/MMP/blob/53e5ba1a99cff54a19cae10b910942ef991710e2/MMP/AlgebraicGeometry/MMP/Fourfold/AlgClosed/Termination.lean#L63)
- [Parity of differentials in genus zero and one](https://github.com/AxiomMath/parity-differential/tree/2b7f353175cfded199801b845041b663ff67bad1) · `AxiomMath/parity-differential` · [Lean 4.34.0-rc2](https://github.com/AxiomMath/parity-differential/blob/2b7f353175cfded199801b845041b663ff67bad1/lean-toolchain)
- [Resolution of singularities in characteristic zero](https://github.com/resolutionorg/hironaka/tree/044d89c9455859446fc5e986667319f910e15f4b) · `resolutionorg/hironaka` · [Lean 4.35.0](https://github.com/resolutionorg/hironaka/blob/044d89c9455859446fc5e986667319f910e15f4b/lean-toolchain)
- [Toric varieties](https://github.com/YaelDillies/toric/tree/328ab4965e0af3caebc2eac2f89ae81149b157a3) · `YaelDillies/toric` · [Lean 4.37.0-rc1](https://github.com/YaelDillies/toric/blob/328ab4965e0af3caebc2eac2f89ae81149b157a3/lean-toolchain)
- [abc over ℚ, class groups and effective Roth · Levent Alpöge et al. (mirror)](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11) · `Deicyde/alpoge-dec14` · [Lean 4.34.1](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/lean-toolchain)
  - [Mordell for plane curves](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/MordellPlaneCurvesProved.lean#L16)
- [Bombieri–Lang, Faltings cosets and Szpiro over number fields · Levent Alpöge et al. (mirror)](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05) · `Deicyde/alpoge-dec14` · [Lean 4.34.1](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/lean-toolchain)
  - [Bombieri–Lang bound](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/BombieriLangConjectureProvedA.lean#L50) · [Bombieri–Lang heights with forms](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/BombieriLangHeightsProvedC.lean#L34) · [Ackermann bounds for cosets](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/EffectiveFaltingsCosetsProved.lean#L208) ([Use / 用法](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/EffectiveFaltingsCosetsProved.lean#L215)) · [Weight cutoff for cosets](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/EffectiveFaltingsCosetsProved.lean#L211) · [Effective Faltings for cosets](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/EffectiveFaltingsCosetsProved.lean#L214)
- [Bondal–Thomsen collections](https://github.com/AxiomMath/BondalThomsen/tree/9a2bdcdcf6b25710459f7f476c9c62de3039b7bb) · `AxiomMath/BondalThomsen` · [Lean 4.35.0-rc2](https://github.com/AxiomMath/BondalThomsen/blob/9a2bdcdcf6b25710459f7f476c9c62de3039b7bb/lean-toolchain)
- [Effective Faltings, sharp Mordell and relative abc · Levent Alpöge et al. (mirror)](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-02) · `Deicyde/alpoge-dec14` · [Lean 4.34.1](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-02/lean-toolchain)
  - [Bogomolov–Miyaoka–Yau](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-02/src/Statements/BogomolovMiyaokaYauProved.lean#L10) · [Effective Faltings](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-02/src/Statements/EffectiveFaltingsProved.lean#L26) · [Effective Shafarevich](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-02/src/Statements/EffectiveShafarevichProved.lean#L4)
- [Explicit Bombieri–Lang height bounds · Levent Alpöge et al. (mirror)](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-09) · `Deicyde/alpoge-dec14` · [Lean 4.34.1](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-09/lean-toolchain)
  - [Explicit computation of Bombieri–Lang heights](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-09/src/Statements/BombieriLangHeightsProvedD.lean#L37)
- [Lang–Silverman, torsion and Shafarevich bounds · Levent Alpöge et al. (mirror)](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01) · `Deicyde/alpoge-dec14` · [Lean 4.34.1](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/lean-toolchain)
  - [Lang–Vojta finiteness](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/BombieriLangConjectureProvedB.lean#L45) · [Lang–Silverman conjecture](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/LangSilvermanConjectureProved.lean#L136) · [Shafarevich for hypersurfaces](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/ShafarevichVarietiesProvedA.lean#L16) · [Shafarevich for varieties](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/ShafarevichVarietiesProvedB.lean#L60) · [Torsion conjecture](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/TorsionConjectureProved.lean#L44)
- [Uniform Bombieri–Lang and strong Serre uniformity · Levent Alpöge et al. (mirror)](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04) · `Deicyde/alpoge-dec14` · [Lean 4.34.1](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04/lean-toolchain)
  - [Bombieri–Lang heights from equations](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04/src/Statements/BombieriLangHeightsProvedA.lean#L105) · [Bombieri–Lang for hypersurfaces](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04/src/Statements/BombieriLangHypersurfaceProved.lean#L58) · [Uniform Bombieri–Lang](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04/src/Statements/UniformBombieriLangProved.lean#L21)
- [Vojta, sharp effective Mordell and large Galois images · Levent Alpöge et al. (mirror)](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06) · `Deicyde/alpoge-dec14` · [Lean 4.34.1](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06/lean-toolchain)
  - [Vojta conjecture](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06/src/Statements/VojtaConjectureProved.lean#L4)
- [Zilber–Pink and height bounds · Levent Alpöge et al. (mirror)](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zilber-pink) · `Deicyde/alpoge-dec14` · [Lean 4.34.1](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zilber-pink/lean-toolchain)
  - [Zilber–Pink conjecture](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zilber-pink/src/Statements/ZilberPinkConjectureProvedC.lean#L5) · [Zilber–Pink heights](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zilber-pink/src/Statements/ZilberPinkHeightsProvedC.lean#L4)

[↑ Top](#overview)

<a name="stability"></a>

## Derived categories and stability · 导出范畴与稳定性

- [Bondal–Thomsen collections](https://github.com/AxiomMath/BondalThomsen/tree/9a2bdcdcf6b25710459f7f476c9c62de3039b7bb) · `AxiomMath/BondalThomsen` · [Lean 4.35.0-rc2](https://github.com/AxiomMath/BondalThomsen/blob/9a2bdcdcf6b25710459f7f476c9c62de3039b7bb/lean-toolchain)
- [Bridgeland stability](https://github.com/mattrobball/BridgelandStability/tree/b858822408838e40cf5077aea233dc1dc660c461) · `mattrobball/BridgelandStability` · [Lean 4.33.0](https://github.com/mattrobball/BridgelandStability/blob/b858822408838e40cf5077aea233dc1dc660c461/lean-toolchain)
- [Harder–Narasimhan theory](https://github.com/YijunYuan/HarderNarasimhan/tree/20220e90b72c81d0c9008a96bf6735526cb2eaff) · `YijunYuan/HarderNarasimhan` · [Lean 4.31.0](https://github.com/YijunYuan/HarderNarasimhan/blob/20220e90b72c81d0c9008a96bf6735526cb2eaff/lean-toolchain)

[↑ Top](#overview)
