<!-- Generated from topics.json and data/*.json with python code/awesome.py --readme -->
<a name="overview"></a>

# Geometry and topology · 几何与拓扑

[All subjects](../README.md) · [中文目录](../README_zh.md) · [By team](teams.md) · [使用说明 / Guide](usage.md)

[Submit a project / 提交项目](../CONTRIBUTING.md) · [data/geometry.json](../data/geometry.json)

- [Euclidean geometry · 欧氏几何](#euclidean) (7)
- [Sphere packing and lattices · 球堆积与格](#packings) (6)
- [Convex bodies and polyhedra · 凸几何与多面体](#convex) (5)
- [Kakeya and geometric Ramsey theory · 挂谷与几何拉姆齐理论](#incidence) (6)
- [Topology and homotopy · 拓扑与同伦论](#topology) (14)
- [Manifolds and differential topology · 流形与微分拓扑](#manifolds) (10)

<a name="euclidean"></a>

## Euclidean geometry · 欧氏几何

- [Equidecompositions of regular polygons using at most four translations](https://github.com/kanicoro0/regular-polygon-four-translations/tree/78c2bb806cd3a7f0906d1ee198c0c29d89ad4eb8) · `kanicoro0/regular-polygon-four-translations` · [Lean 4.19.0](https://github.com/kanicoro0/regular-polygon-four-translations/blob/78c2bb806cd3a7f0906d1ee198c0c29d89ad4eb8/lean-toolchain)
- [Euclidean geometry](https://github.com/project-numina/LeanGeo/tree/9212b89ef0cb08adb049b32f6332a1f2b9e551ab) · `project-numina/LeanGeo` · [Lean 4.15.0](https://github.com/project-numina/LeanGeo/blob/9212b89ef0cb08adb049b32f6332a1f2b9e551ab/lean-toolchain)
- [Euclidean geometry benchmark · Numina copy](https://github.com/project-numina/LeanEuclid/tree/95fb0053b671806d236c783aa1da7432eeacf1b2) · `project-numina/LeanEuclid` · [Lean 4.8.0-rc2](https://github.com/project-numina/LeanEuclid/blob/95fb0053b671806d236c783aa1da7432eeacf1b2/lean-toolchain)
- [Euclidean geometry benchmark · original repository](https://github.com/loganrjmurphy/LeanEuclid/tree/33a72c0fa83914202532998a2e7b8771295c3cc7) · `loganrjmurphy/LeanEuclid` · [Lean 4.19.0](https://github.com/loganrjmurphy/LeanEuclid/blob/33a72c0fa83914202532998a2e7b8771295c3cc7/lean-toolchain)
- [Every regular polygon divides into four congruent parts](https://github.com/dtq1997/regular-polygons-in-four/tree/ba6bae3cdbe144e1ca83dc403bf22b58a14930cb) · `dtq1997/regular-polygons-in-four` · [Lean 4.37.1](https://github.com/dtq1997/regular-polygons-in-four/blob/ba6bae3cdbe144e1ca83dc403bf22b58a14930cb/lean-toolchain)
- [Geodesic midpoint rigidity](https://github.com/JD-Jones-ASES/PlanarMidpoint/tree/148b39618710caf576189cbdb75551cec1735201) · `JD-Jones-ASES/PlanarMidpoint` · [Lean 4.35.0-rc3](https://github.com/JD-Jones-ASES/PlanarMidpoint/blob/148b39618710caf576189cbdb75551cec1735201/lean-toolchain)
- [Synthetic Euclidean geometry](https://github.com/ah1112/synthetic_euclid_4/tree/4e20409da008849747314d734855ba4f745cd30a) · `ah1112/synthetic_euclid_4` · [Lean 4.28.0](https://github.com/ah1112/synthetic_euclid_4/blob/4e20409da008849747314d734855ba4f745cd30a/lean-toolchain)

[↑ Top](#overview)

<a name="packings"></a>

## Sphere packing and lattices · 球堆积与格

- [Counting lattice triangles](https://github.com/AxiomMath/paucity/tree/445e6b5aad65472fb7a0658798075ea8caa87b9a) · `AxiomMath/paucity` · [Lean 4.33.0-rc1](https://github.com/AxiomMath/paucity/blob/445e6b5aad65472fb7a0658798075ea8caa87b9a/lean-toolchain)
- [Eight-dimensional sphere packing · E₈ lattice](https://github.com/thefundamentaltheor3m/Sphere-Packing-Lean/tree/9cc76ab7daf2fb673bdd8b27802f570042aaa890) · `thefundamentaltheor3m/Sphere-Packing-Lean` · [Lean 4.37.0-rc1](https://github.com/thefundamentaltheor3m/Sphere-Packing-Lean/blob/9cc76ab7daf2fb673bdd8b27802f570042aaa890/lean-toolchain)
  - [E₈ packing density](https://github.com/thefundamentaltheor3m/Sphere-Packing-Lean/blob/9cc76ab7daf2fb673bdd8b27802f570042aaa890/SpherePacking/Basic/E8.lean#L673) · [E₈ fundamental domain volume](https://github.com/thefundamentaltheor3m/Sphere-Packing-Lean/blob/9cc76ab7daf2fb673bdd8b27802f570042aaa890/SpherePacking/Basic/E8.lean#L648) ([Use / 用法](https://github.com/thefundamentaltheor3m/Sphere-Packing-Lean/blob/9cc76ab7daf2fb673bdd8b27802f570042aaa890/SpherePacking/Basic/E8.lean#L670))
- [Lattice triangles](https://github.com/AxiomMath/lattice-triangle/tree/102f7c7e511c65080ae26639c04af2d4c2571b4c) · `AxiomMath/lattice-triangle` · [Lean 4.34.0-rc2](https://github.com/AxiomMath/lattice-triangle/blob/102f7c7e511c65080ae26639c04af2d4c2571b4c/lean-toolchain)
- [Optimal packing of eleven squares · native_decide certificates](https://github.com/Queuingtheorydotcom/11SquaresFormalized/tree/cdc746ed907d258057c283aeb6d077cb2c27e349) · `Queuingtheorydotcom/11SquaresFormalized` · [Lean 4.34.1](https://github.com/Queuingtheorydotcom/11SquaresFormalized/blob/cdc746ed907d258057c283aeb6d077cb2c27e349/lean-toolchain)
- [Pick’s theorem](https://github.com/rkirov/jordan_pick/tree/2f997357a47a732b5e5afb7e42857c6225649845) · `rkirov/jordan_pick` · [Lean 4.32.2](https://github.com/rkirov/jordan_pick/blob/2f997357a47a732b5e5afb7e42857c6225649845/lean-toolchain)
- [Sphere packing in dimensions 8 and 24 · Math Inc. version](https://github.com/math-inc/Sphere-Packing-Lean/tree/1e98fb493088948ca7bbf47d7faed49cc5b39fc4) · `math-inc/Sphere-Packing-Lean` · [Lean 4.28.0](https://github.com/math-inc/Sphere-Packing-Lean/blob/1e98fb493088948ca7bbf47d7faed49cc5b39fc4/lean-toolchain)

[↑ Top](#overview)

<a name="convex"></a>

## Convex bodies and polyhedra · 凸几何与多面体

- [Main theorem of polytopes](https://github.com/Jun2M/Main-theorem-of-polytopes/tree/1cf5a280987b5f53b4ddf185979ba02ac9f9e76a) · `Jun2M/Main-theorem-of-polytopes` · [Lean 4.7.0-rc2](https://github.com/Jun2M/Main-theorem-of-polytopes/blob/1cf5a280987b5f53b4ddf185979ba02ac9f9e76a/lean-toolchain)
- [Moving sofa problem](https://github.com/deancureton/MovingSofa/tree/4d5569131940815f47a9ccf3e90a4c5043c56127) · `deancureton/MovingSofa` · [Lean 4.35.0-rc1](https://github.com/deancureton/MovingSofa/blob/4d5569131940815f47a9ccf3e90a4c5043c56127/lean-toolchain)
- [Noperthedron and the Rupert property](https://github.com/jcreedcmu/Noperthedron/tree/b5d6a8d1ca1e03d5cb9e4749da84a64c6db4f677) · `jcreedcmu/Noperthedron` · [Lean 4.36.0](https://github.com/jcreedcmu/Noperthedron/blob/b5d6a8d1ca1e03d5cb9e4749da84a64c6db4f677/lean-toolchain)
- [Rupert’s problem for convex polyhedra](https://github.com/dwrensha/Rupert.lean/tree/53702ca24517e415876414dca65463ae85db3d9f) · `dwrensha/Rupert.lean` · [Lean 4.35.0](https://github.com/dwrensha/Rupert.lean/blob/53702ca24517e415876414dca65463ae85db3d9f/lean-toolchain)
- [OpenAI mathematics · selected papers in Lean](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI) · `openai/math` · [Lean 4.34.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/lean-toolchain)
  - [Symmetric Mahler inequality](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/Analysis/Mahler/MainTheorem.lean#L12)

[↑ Top](#overview)

<a name="incidence"></a>

## Kakeya and geometric Ramsey theory · 挂谷与几何拉姆齐理论

- [Erdős 173 · monochromatic triangles in plane two-colorings](https://github.com/plasma-ai/erdos-173/tree/aecd9f4346a62acacbef0f430cadd86055866207) · `plasma-ai/erdos-173` · [Lean 4.35.0](https://github.com/plasma-ai/erdos-173/blob/aecd9f4346a62acacbef0f430cadd86055866207/lean-toolchain)
  - [Monochromatic copies](https://github.com/plasma-ai/erdos-173/blob/aecd9f4346a62acacbef0f430cadd86055866207/Solution.lean#L26) · [Right triangle case](https://github.com/plasma-ai/erdos-173/blob/aecd9f4346a62acacbef0f430cadd86055866207/Solution.lean#L35)
- [Erdős 188 · planar coloring bounds 8 ≤ K* ≤ 42](https://github.com/plasma-ai/erdos-188/tree/0d6baed8b22fe454d9d2291ac096647baf476669) · `plasma-ai/erdos-188` · [Lean 4.35.0-rc4](https://github.com/plasma-ai/erdos-188/blob/0d6baed8b22fe454d9d2291ac096647baf476669/lean-toolchain)
  - [Upper bound 42](https://github.com/plasma-ai/erdos-188/blob/0d6baed8b22fe454d9d2291ac096647baf476669/Solution.lean#L19) · [Lower bound 8](https://github.com/plasma-ai/erdos-188/blob/0d6baed8b22fe454d9d2291ac096647baf476669/Solution.lean#L14)
- [Kakeya in three dimensions](https://github.com/project-numina/kakeya-3d/tree/a26427e3c2fcaf9f98694fbd0d4dd49e41dcf5e3) · `project-numina/kakeya-3d` · [Lean 4.32.0-rc1](https://github.com/project-numina/kakeya-3d/blob/a26427e3c2fcaf9f98694fbd0d4dd49e41dcf5e3/lean-toolchain)
  - [Sticky Frostman reduction](https://github.com/project-numina/kakeya-3d/blob/a26427e3c2fcaf9f98694fbd0d4dd49e41dcf5e3/Unconditional/StickyFrostman.lean#L21)
- [Kakeya sets over finite fields](https://github.com/math-inc/KakeyaFiniteFields/tree/3f514e300d49578bee607917e7214988bd8d71b4) · `math-inc/KakeyaFiniteFields` · [Lean 4.26.0-rc2](https://github.com/math-inc/KakeyaFiniteFields/blob/3f514e300d49578bee607917e7214988bd8d71b4/lean-toolchain)
- [Sticky Kakeya sets in three dimensions](https://github.com/M32026/3d-sticky-kakeya/tree/f9d15cd69ba86ac70a3299413a2a78d763733b74) · `M32026/3d-sticky-kakeya` · [Lean 4.32.0-rc1](https://github.com/M32026/3d-sticky-kakeya/blob/f9d15cd69ba86ac70a3299413a2a78d763733b74/lean-toolchain)
- [Erdős unit distances · Alpöge’s work on the uniform-constant conjecture](https://github.com/kim-em/erdos-unit-distance/tree/d748fd08b40a72f61e982325f2f0599228ca08b3) · `kim-em/erdos-unit-distance` · [Lean 4.32.2](https://github.com/kim-em/erdos-unit-distance/blob/d748fd08b40a72f61e982325f2f0599228ca08b3/lean-toolchain)

[↑ Top](#overview)

<a name="topology"></a>

## Topology and homotopy · 拓扑与同伦论

- [Aperiodic monotiles](https://github.com/jsm28/AperiodicMonotilesLean/tree/19f004bf8fbcbfc2df810875010038f86594104e) · `jsm28/AperiodicMonotilesLean` · [Lean 4.37.0-rc1](https://github.com/jsm28/AperiodicMonotilesLean/blob/19f004bf8fbcbfc2df810875010038f86594104e/lean-toolchain)
- [Banach–Tarski paradox](https://github.com/Bergschaf/lean-banach-tarski/tree/1c6bf6edb1dff258a7967a51986f7139bf89a51b) · `Bergschaf/lean-banach-tarski` · [Lean 4.25.0-rc2](https://github.com/Bergschaf/lean-banach-tarski/blob/1c6bf6edb1dff258a7967a51986f7139bf89a51b/lean-toolchain)
- [Covering spaces](https://github.com/AlexKontorovich/CoveringSpacesProject/tree/0a4f80df363ca93c7028bf186203e733f2dcf1ca) · `AlexKontorovich/CoveringSpacesProject` · [Lean 4.29.0-rc8](https://github.com/AlexKontorovich/CoveringSpacesProject/blob/0a4f80df363ca93c7028bf186203e733f2dcf1ca/lean-toolchain)
- [Directed topology](https://github.com/Dominique-Lawson/Directed-Topology-Lean-4/tree/009529606c66d37ef93b4b81b8587f71ce4d2c56) · `Dominique-Lawson/Directed-Topology-Lean-4` · [Lean 4.6.0-rc1](https://github.com/Dominique-Lawson/Directed-Topology-Lean-4/blob/009529606c66d37ef93b4b81b8587f71ce4d2c56/lean-toolchain)
- [Problems 361, 383, 388, 389, 391 and 478 from Open Problems in Topology II](https://github.com/OurGoldbachProofs/topology-selection-and-covering/tree/70eb65d6f6266898e901a9d4d0582e78ac50d031) · `OurGoldbachProofs/topology-selection-and-covering` · [Lean 4.36.0](https://github.com/OurGoldbachProofs/topology-selection-and-covering/blob/70eb65d6f6266898e901a9d4d0582e78ac50d031/lean-toolchain)
- [Stable Adams conjecture at a prime](https://github.com/AxiomMath/StableAdams/tree/7c47f828a35db6ba4bb49c7835e50ae1480ba35c) · `AxiomMath/StableAdams` · [Lean 4.37.0-rc1](https://github.com/AxiomMath/StableAdams/blob/7c47f828a35db6ba4bb49c7835e50ae1480ba35c/lean-toolchain)
- [Classification of compact surfaces](https://github.com/mccorvie/classification-of-surfaces/tree/e3c7230fe78d7b056a415d9ecae6f77887046b32) · `mccorvie/classification-of-surfaces` · [Lean 4.32.0](https://github.com/mccorvie/classification-of-surfaces/blob/e3c7230fe78d7b056a415d9ecae6f77887046b32/lean-toolchain)
- [Classification of one-dimensional manifolds](https://github.com/sweeneyde/1mfld/tree/83e961ba28dd8182e7bae844756aba614eb1512e) · `sweeneyde/1mfld` · [Lean 4.33.0](https://github.com/sweeneyde/1mfld/blob/83e961ba28dd8182e7bae844756aba614eb1512e/lean-toolchain)
- [Condensed mathematics](https://github.com/dagurtomas/LeanCondensed/tree/339ecc99fdc4bdb68ef248c16da0148dce61a639) · `dagurtomas/LeanCondensed` · [Lean 4.34.0-rc2](https://github.com/dagurtomas/LeanCondensed/blob/339ecc99fdc4bdb68ef248c16da0148dce61a639/lean-toolchain)
- [Exotic 4-sphere · Alpöge’s claimed counterexample to the smooth 4D Poincaré conjecture](https://github.com/manolesc/ExoticFourSphere/tree/5845c7a2c1838138f1b73a862cb7225736977f77) · `manolesc/ExoticFourSphere` · [Lean 4.33.1](https://github.com/manolesc/ExoticFourSphere/blob/5845c7a2c1838138f1b73a862cb7225736977f77/lean-toolchain)
- [Local compactness of the adele ring](https://github.com/smmercuri/adele-ring_locally-compact/tree/e8e34608c139ee95a1e21d9d24f138524196a2e1) · `smmercuri/adele-ring_locally-compact` · [Lean 4.10.0-rc2](https://github.com/smmercuri/adele-ring_locally-compact/blob/e8e34608c139ee95a1e21d9d24f138524196a2e1/lean-toolchain)
- [Model categories of topological spaces and simplicial sets](https://github.com/joelriou/topcat-model-category/tree/6c0c356fea469689fe76baeb47ba773460dfacee) · `joelriou/topcat-model-category` · [Lean 4.25.0-rc2](https://github.com/joelriou/topcat-model-category/blob/6c0c356fea469689fe76baeb47ba773460dfacee/lean-toolchain)
- [Sphere eversion and the h-principle](https://github.com/leanprover-community/sphere-eversion/tree/33ab3d626854a0f0f04ed5772e3102d652e96475) · `leanprover-community/sphere-eversion` · [Lean 4.35.0](https://github.com/leanprover-community/sphere-eversion/blob/33ab3d626854a0f0f04ed5772e3102d652e96475/lean-toolchain)
  - [Sphere eversion](https://github.com/leanprover-community/sphere-eversion/blob/33ab3d626854a0f0f04ed5772e3102d652e96475/SphereEversion/Local/SphereEversion.lean#L416) ([Use / 用法](https://github.com/leanprover-community/sphere-eversion/blob/33ab3d626854a0f0f04ed5772e3102d652e96475/SphereEversion/Local/SphereEversion.lean#L441)) · [Local h-principle step](https://github.com/leanprover-community/sphere-eversion/blob/33ab3d626854a0f0f04ed5772e3102d652e96475/SphereEversion/Local/HPrinciple.lean#L453) ([Use / 用法](https://github.com/leanprover-community/sphere-eversion/blob/33ab3d626854a0f0f04ed5772e3102d652e96475/SphereEversion/Local/HPrinciple.lean#L558))
- [Supersingular congruences and modular forms](https://github.com/AxiomMath/SupersingularCongruences/tree/e2764c15b50f13b6977d681211c17d6b8fc05635) · `AxiomMath/SupersingularCongruences` · [Lean 4.34.0](https://github.com/AxiomMath/SupersingularCongruences/blob/e2764c15b50f13b6977d681211c17d6b8fc05635/lean-toolchain)

[↑ Top](#overview)

<a name="manifolds"></a>

## Manifolds and differential topology · 流形与微分拓扑

- [Calabi conjecture · Yau’s theorem](https://github.com/wxkj99/calabi-yau/tree/91b1ddf000c7028bc42ae6102eba0e2042eb37ff) · `wxkj99/calabi-yau` · [Lean 4.34.1](https://github.com/wxkj99/calabi-yau/blob/91b1ddf000c7028bc42ae6102eba0e2042eb37ff/lean-toolchain)
- [Categorical differential geometry](https://github.com/peabrainiac/lean-catdg/tree/1ee4a2614b033dd1b4aded95759eb31eb9b0fbf4) · `peabrainiac/lean-catdg` · [Lean 4.29.0](https://github.com/peabrainiac/lean-catdg/blob/1ee4a2614b033dd1b4aded95759eb31eb9b0fbf4/lean-toolchain)
- [Classification of compact surfaces](https://github.com/mccorvie/classification-of-surfaces/tree/e3c7230fe78d7b056a415d9ecae6f77887046b32) · `mccorvie/classification-of-surfaces` · [Lean 4.32.0](https://github.com/mccorvie/classification-of-surfaces/blob/e3c7230fe78d7b056a415d9ecae6f77887046b32/lean-toolchain)
- [Classification of one-dimensional manifolds](https://github.com/sweeneyde/1mfld/tree/83e961ba28dd8182e7bae844756aba614eb1512e) · `sweeneyde/1mfld` · [Lean 4.33.0](https://github.com/sweeneyde/1mfld/blob/83e961ba28dd8182e7bae844756aba614eb1512e/lean-toolchain)
- [Differential geometry and Ricci flow](https://github.com/qinz1yang/differential-geometry/tree/260d78bde1734eea2c25ed8b015c254d680f481f) · `qinz1yang/differential-geometry` · [Lean 4.36.0](https://github.com/qinz1yang/differential-geometry/blob/260d78bde1734eea2c25ed8b015c254d680f481f/lean-toolchain)
- [Exotic 4-sphere · Alpöge’s claimed counterexample to the smooth 4D Poincaré conjecture](https://github.com/manolesc/ExoticFourSphere/tree/5845c7a2c1838138f1b73a862cb7225736977f77) · `manolesc/ExoticFourSphere` · [Lean 4.33.1](https://github.com/manolesc/ExoticFourSphere/blob/5845c7a2c1838138f1b73a862cb7225736977f77/lean-toolchain)
- [Hopf problem · a complex structure on the six-sphere](https://github.com/plby/HopfProblem/tree/9ac8a456b526527837d7082ff775213ca8bc9809) · `plby/HopfProblem` · [Lean 4.33.0](https://github.com/plby/HopfProblem/blob/9ac8a456b526527837d7082ff775213ca8bc9809/lean-toolchain)
- [Moreira’s version of Sard’s theorem](https://github.com/urkud/SardMoreira/tree/14bc8a1eeaedb14f9ae95e125c95a5eb4f47f8c5) · `urkud/SardMoreira` · [Lean 4.27.0-rc1](https://github.com/urkud/SardMoreira/blob/14bc8a1eeaedb14f9ae95e125c95a5eb4f47f8c5/lean-toolchain)
- [Sard’s theorem](https://github.com/fpvandoorn/sard/tree/77da83ff581fc9bf8af67e18ba8949cf555cc41c) · `fpvandoorn/sard` · [Lean 4.12.0](https://github.com/fpvandoorn/sard/blob/77da83ff581fc9bf8af67e18ba8949cf555cc41c/lean-toolchain)
- [Sphere eversion and the h-principle](https://github.com/leanprover-community/sphere-eversion/tree/33ab3d626854a0f0f04ed5772e3102d652e96475) · `leanprover-community/sphere-eversion` · [Lean 4.35.0](https://github.com/leanprover-community/sphere-eversion/blob/33ab3d626854a0f0f04ed5772e3102d652e96475/lean-toolchain)
  - [Sphere eversion](https://github.com/leanprover-community/sphere-eversion/blob/33ab3d626854a0f0f04ed5772e3102d652e96475/SphereEversion/Local/SphereEversion.lean#L416) ([Use / 用法](https://github.com/leanprover-community/sphere-eversion/blob/33ab3d626854a0f0f04ed5772e3102d652e96475/SphereEversion/Local/SphereEversion.lean#L441)) · [Local h-principle step](https://github.com/leanprover-community/sphere-eversion/blob/33ab3d626854a0f0f04ed5772e3102d652e96475/SphereEversion/Local/HPrinciple.lean#L453) ([Use / 用法](https://github.com/leanprover-community/sphere-eversion/blob/33ab3d626854a0f0f04ed5772e3102d652e96475/SphereEversion/Local/HPrinciple.lean#L558))

[↑ Top](#overview)
