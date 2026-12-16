<!-- Generated from topics.json and data/*.json with python code/awesome.py --readme -->
<a name="overview"></a>

# Logic and foundations · 逻辑与数学基础

[All subjects](../README.md) · [中文目录](../README_zh.md) · [By team](teams.md) · [使用说明 / Guide](usage.md)

[Submit a project / 提交项目](../CONTRIBUTING.md) · [data/logic.json](../data/logic.json)

- [Set theory and cardinal arithmetic · 集合论与基数算术](#sets) (7)
- [Mathematical logic and models · 数理逻辑与模型论](#formal-logic) (10)
- [Incompleteness and arithmetic · 不完备性与算术](#incompleteness) (3)
- [Modal and provability logic · 模态逻辑与可证性](#modal) (5)
- [Type theory and lambda calculus · 类型论与 λ 演算](#types) (11)
- [Category theory · 范畴论](#categories) (15)
- [Higher categories and homotopy · 高阶范畴与同伦](#higher) (6)
- [Computability and program logic · 可计算性与程序逻辑](#semantics) (12)

<a name="sets"></a>

## Set theory and cardinal arithmetic · 集合论与基数算术

- [Borel determinacy](https://github.com/sven-manthe/A-formalization-of-Borel-determinacy-in-Lean/tree/42bc874b2357ca7e7573b31854a0d09761e11e41) · `sven-manthe/A-formalization-of-Borel-determinacy-in-Lean` · [Lean 4.28.0-rc1](https://github.com/sven-manthe/A-formalization-of-Borel-determinacy-in-Lean/blob/42bc874b2357ca7e7573b31854a0d09761e11e41/lean-toolchain)
- [Consistency of Quine’s New Foundations](https://github.com/leanprover-community/con-nf/tree/73f4033c7db83bce99c327606ad1ed9e947cd7f9) · `leanprover-community/con-nf` · [Lean 4.37.0-rc1](https://github.com/leanprover-community/con-nf/blob/73f4033c7db83bce99c327606ad1ed9e947cd7f9/lean-toolchain)
- [Consistency of ZF from excluded middle](https://github.com/digama0/ConZF/tree/ac9f5938defe171bcdbef7e5469bc4a489392c17) · `digama0/ConZF` · [Lean 4.34.0-rc2](https://github.com/digama0/ConZF/blob/ac9f5938defe171bcdbef7e5469bc4a489392c17/lean-toolchain)
- [PCF bounds on cardinal exponentiation](https://github.com/EgoFakeFantasy/PCFAlephOmega4/tree/9ecf082bec79e00b62d44548aa4cf2fa2c096adf) · `EgoFakeFantasy/PCFAlephOmega4` · [Lean 4.30.0](https://github.com/EgoFakeFantasy/PCFAlephOmega4/blob/9ecf082bec79e00b62d44548aa4cf2fa2c096adf/lean-toolchain)
- [Possible cofinalities](https://github.com/YnirPaz/PCF-Theory/tree/a9e00b838852da97ae5d1c6f94af14ea78a14317) · `YnirPaz/PCF-Theory` · [Lean 4.18.0-rc1](https://github.com/YnirPaz/PCF-Theory/blob/a9e00b838852da97ae5d1c6f94af14ea78a14317/lean-toolchain)
- [Set theory and ZFC](https://github.com/lanxinge/YesMetaZFC/tree/7b7a99ed15fc877936e71d97396066f94c7c4fea) · `lanxinge/YesMetaZFC` · [Lean 4.36.0](https://github.com/lanxinge/YesMetaZFC/blob/7b7a99ed15fc877936e71d97396066f94c7c4fea/lean-toolchain)
- [Zermelo–Fraenkel set theory](https://github.com/VTrelat/ZFLean/tree/6a59d39721c79a99417404cea6a4be26bc021968) · `VTrelat/ZFLean` · [Lean 4.33.0](https://github.com/VTrelat/ZFLean/blob/6a59d39721c79a99417404cea6a4be26bc021968/lean-toolchain)

[↑ Top](#overview)

<a name="formal-logic"></a>

## Mathematical logic and models · 数理逻辑与模型论

- [Existential rules](https://github.com/monsterkrampe/Existential-Rules-in-Lean/tree/da214448e82186aa6f6a853c9e9f59c08be54c59) · `monsterkrampe/Existential-Rules-in-Lean` · [Lean 4.34.0](https://github.com/monsterkrampe/Existential-Rules-in-Lean/blob/da214448e82186aa6f6a853c9e9f59c08be54c59/lean-toolchain)
- [Foundations of mathematical logic](https://github.com/FormalizedFormalLogic/Foundation/tree/14119ba5988abb0b18853362c94f7cde76673b50) · `FormalizedFormalLogic/Foundation` · [Lean 4.36.0](https://github.com/FormalizedFormalLogic/Foundation/blob/14119ba5988abb0b18853362c94f7cde76673b50/lean-toolchain)
- [Joyal representation theorem for Heyting algebras](https://github.com/awodey/joyal/tree/204ed6b16da16c9d58dddb9ff187cd410df8a8c8) · `awodey/joyal` · [Lean 4.8.0-rc2](https://github.com/awodey/joyal/blob/204ed6b16da16c9d58dddb9ff187cd410df8a8c8/lean-toolchain)
- [Logic library](https://github.com/fgdorais/logic4/tree/2e7020e15dd92d4925ec2db48ecc7f998b37d7f4) · `fgdorais/logic4` · [Lean 4.29.0-rc3](https://github.com/fgdorais/logic4/blob/2e7020e15dd92d4925ec2db48ecc7f998b37d7f4/lean-toolchain)
- [Many-sorted model theory](https://github.com/Mathias-Stout/Many-sorted-model-theory/tree/72fe6a5f08d4e6a58b207132f82cc3de93e57131) · `Mathias-Stout/Many-sorted-model-theory` · [Lean 4.36.0](https://github.com/Mathias-Stout/Many-sorted-model-theory/blob/72fe6a5f08d4e6a58b207132f82cc3de93e57131/lean-toolchain)
- [Model theory and logic notes](https://github.com/a2435191/lean-logic-formalization/tree/52447ae389f594afa3ba82b9250c68ce300996bd) · `a2435191/lean-logic-formalization` · [Lean 4.20.0-rc5](https://github.com/a2435191/lean-logic-formalization/blob/52447ae389f594afa3ba82b9250c68ce300996bd/lean-toolchain)
- [Arithmetization](https://github.com/FormalizedFormalLogic/Arithmetization/tree/749110b480d3f6fd554636ea111edaabbe6ce0d8) · `FormalizedFormalLogic/Arithmetization` · [Lean 4.17.0-rc1](https://github.com/FormalizedFormalLogic/Arithmetization/blob/749110b480d3f6fd554636ea111edaabbe6ce0d8/lean-toolchain)
- [Counting k-CNF assignments and the exponential time hypothesis](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b/eth) · `anthropics/formal-math` · [Lean 4.33.1](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/eth/lean-toolchain)
- [Datalog entailment](https://github.com/knowsys/CertifyingDatalog/tree/04182ba2be1732d808befb006206bd79a81c04d8) · `knowsys/CertifyingDatalog` · [Lean 4.36.0](https://github.com/knowsys/CertifyingDatalog/blob/04182ba2be1732d808befb006206bd79a81c04d8/lean-toolchain)
- [Incompleteness theorems](https://github.com/FormalizedFormalLogic/Incompleteness/tree/52232b787a6e3a048ccb447383a842a84b711bb8) · `FormalizedFormalLogic/Incompleteness` · [Lean 4.16.0-rc2](https://github.com/FormalizedFormalLogic/Incompleteness/blob/52232b787a6e3a048ccb447383a842a84b711bb8/lean-toolchain)

[↑ Top](#overview)

<a name="incompleteness"></a>

## Incompleteness and arithmetic · 不完备性与算术

- [Arithmetization](https://github.com/FormalizedFormalLogic/Arithmetization/tree/749110b480d3f6fd554636ea111edaabbe6ce0d8) · `FormalizedFormalLogic/Arithmetization` · [Lean 4.17.0-rc1](https://github.com/FormalizedFormalLogic/Arithmetization/blob/749110b480d3f6fd554636ea111edaabbe6ce0d8/lean-toolchain)
- [Bounded arithmetic](https://github.com/ruplet/formalization-of-bounded-arithmetic/tree/0477b134d8756fcf312c3b88c1f449e8eec2fea1) · `ruplet/formalization-of-bounded-arithmetic` · [Lean 4.22.0](https://github.com/ruplet/formalization-of-bounded-arithmetic/blob/0477b134d8756fcf312c3b88c1f449e8eec2fea1/lean-toolchain)
- [Incompleteness theorems](https://github.com/FormalizedFormalLogic/Incompleteness/tree/52232b787a6e3a048ccb447383a842a84b711bb8) · `FormalizedFormalLogic/Incompleteness` · [Lean 4.16.0-rc2](https://github.com/FormalizedFormalLogic/Incompleteness/blob/52232b787a6e3a048ccb447383a842a84b711bb8/lean-toolchain)

[↑ Top](#overview)

<a name="modal"></a>

## Modal and provability logic · 模态逻辑与可证性

- [Craig interpolation in Gödel–Löb logic](https://github.com/mgignoux/lean4-gl-coalgebras/tree/1faed382f0c4d2b6656801a595b9dd2a4b0c2ea6) · `mgignoux/lean4-gl-coalgebras` · [Lean 4.28.0](https://github.com/mgignoux/lean4-gl-coalgebras/blob/1faed382f0c4d2b6656801a595b9dd2a4b0c2ea6/lean-toolchain)
- [Gödel–Löb provability logic](https://github.com/abenenson/godel-loeb/tree/69c42a4c0efd5dfaed1d0a334144e70d1d577553) · `abenenson/godel-loeb` · [Lean 4.29.1](https://github.com/abenenson/godel-loeb/blob/69c42a4c0efd5dfaed1d0a334144e70d1d577553/lean-toolchain)
- [Modal logic](https://github.com/jamesj64/lean-modal-logic/tree/90da3f6edbcb29e071f5149fe01258264eeaf2df) · `jamesj64/lean-modal-logic` · [Lean 4.7.0-rc2](https://github.com/jamesj64/lean-modal-logic/blob/90da3f6edbcb29e071f5149fe01258264eeaf2df/lean-toolchain)
- [Propositional dynamic logic and interpolation](https://github.com/m4lvin/lean4-pdl/tree/77fa7c0f9f888decf0b9177645c167d9b87e9701) · `m4lvin/lean4-pdl` · [Lean 4.36.0](https://github.com/m4lvin/lean4-pdl/blob/77fa7c0f9f888decf0b9177645c167d9b87e9701/lean-toolchain)
- [Provability logic](https://github.com/FormalizedFormalLogic/ProvabilityLogic/tree/ab1baa77917703183b93917acf6305469e53f73c) · `FormalizedFormalLogic/ProvabilityLogic` · [Lean 4.34.0](https://github.com/FormalizedFormalLogic/ProvabilityLogic/blob/ab1baa77917703183b93917acf6305469e53f73c/lean-toolchain)

[↑ Top](#overview)

<a name="types"></a>

## Type theory and lambda calculus · 类型论与 λ 演算

- [Dependently typed combinator calculus](https://github.com/lexzaiello/DCC/tree/5f26a668b478157af00039c1b4248c6576ad1e46) · `lexzaiello/DCC` · [Lean 4.30.0-rc2](https://github.com/lexzaiello/DCC/blob/5f26a668b478157af00039c1b4248c6576ad1e46/lean-toolchain)
- [Domain theory](https://github.com/zilberstein/domain-theory/tree/aa19c4458402ece39ff9b2d100ce392498a34baf) · `zilberstein/domain-theory` · [Lean 4.36.0](https://github.com/zilberstein/domain-theory/blob/aa19c4458402ece39ff9b2d100ce392498a34baf/lean-toolchain)
- [Homotopy type theory](https://github.com/rzrn/ground_zero/tree/2cbca29485c2e6f420c120365e00fe3b70db3acf) · `rzrn/ground_zero` · [Lean 4.28.0](https://github.com/rzrn/ground_zero/blob/2cbca29485c2e6f420c120365e00fe3b70db3acf/lean-toolchain)
- [Homotopy type theory in Lean](https://github.com/sinhp/HoTTLean/tree/8a89f6d102155053debdf70b0df184033cd9e184) · `sinhp/HoTTLean` · [Lean 4.25.0-rc2](https://github.com/sinhp/HoTTLean/blob/8a89f6d102155053debdf70b0df184033cd9e184/lean-toolchain)
- [One-point bases in lambda calculus](https://github.com/awesome-lambda-calculus/smallest-one-point-basis/tree/12cd18ed9850227e8d9e004cae87a1e38925cd83) · `awesome-lambda-calculus/smallest-one-point-basis` · [Lean 4.36.0](https://github.com/awesome-lambda-calculus/smallest-one-point-basis/blob/12cd18ed9850227e8d9e004cae87a1e38925cd83/lean-toolchain)
- [Partial combinatory algebras](https://github.com/andrejbauer/partial-combinatory-algebras/tree/8a97af138268bfe1a3bd0e2e21333bd70d14c4ee) · `andrejbauer/partial-combinatory-algebras` · [Lean 4.15.0-rc1](https://github.com/andrejbauer/partial-combinatory-algebras/blob/8a97af138268bfe1a3bd0e2e21333bd70d14c4ee/lean-toolchain)
- [Scott models](https://github.com/catskillsresearch/scott_models/tree/14292b855c6e7286716c429838a5581356a723b6) · `catskillsresearch/scott_models` · [Lean 4.33.0](https://github.com/catskillsresearch/scott_models/blob/14292b855c6e7286716c429838a5581356a723b6/lean-toolchain)
- [Simply typed lambda calculus](https://github.com/amarmaduke/lean-stlc/tree/28e48dbf68b43cb4d32e9f060a5626b8ea1ffc29) · `amarmaduke/lean-stlc` · [Lean 4.26.0](https://github.com/amarmaduke/lean-stlc/blob/28e48dbf68b43cb4d32e9f060a5626b8ea1ffc29/lean-toolchain)
- [Substitution and binding](https://github.com/amarmaduke/lean-subst/tree/6c58747db14e9e33ebc4ff6fb46a31d7612e5b7c) · `amarmaduke/lean-subst` · [Lean 4.35.0](https://github.com/amarmaduke/lean-subst/blob/6c58747db14e9e33ebc4ff6fb46a31d7612e5b7c/lean-toolchain)
- [Iris separation logic](https://github.com/leanprover-community/iris-lean/tree/5cbc794e9c0e1ad557bdc2016f07f39c25777728) · `leanprover-community/iris-lean` · [Lean 4.29.0](https://github.com/leanprover-community/iris-lean/blob/5cbc794e9c0e1ad557bdc2016f07f39c25777728/lean-toolchain)
- [Polynomial functors and interaction trees](https://github.com/Verified-zkEVM/PolyFun/tree/f6eebb367f2a35a3940c5f6b09e802e49e2e3e04) · `Verified-zkEVM/PolyFun` · [Lean 4.36.0](https://github.com/Verified-zkEVM/PolyFun/blob/f6eebb367f2a35a3940c5f6b09e802e49e2e3e04/lean-toolchain)

[↑ Top](#overview)

<a name="categories"></a>

## Category theory · 范畴论

- [Category Theory in Context](https://github.com/rkirov/category-theory-in-context-lean/tree/cae97fae75665bb93d36ff763c9243346806d12a) · `rkirov/category-theory-in-context-lean` · [Lean 4.24.0-rc1](https://github.com/rkirov/category-theory-in-context-lean/blob/cae97fae75665bb93d36ff763c9243346806d12a/lean-toolchain)
- [Category theory notes](https://github.com/compiler64/category-theory-notes/tree/9ef29ace6a625706210ea9c59819780a2371b5e6) · `compiler64/category-theory-notes` · [Lean 4.29.0-rc1](https://github.com/compiler64/category-theory-notes/blob/9ef29ace6a625706210ea9c59819780a2371b5e6/lean-toolchain)
- [Condensed mathematics](https://github.com/dagurtomas/LeanCondensed/tree/339ecc99fdc4bdb68ef248c16da0148dce61a639) · `dagurtomas/LeanCondensed` · [Lean 4.34.0-rc2](https://github.com/dagurtomas/LeanCondensed/blob/339ecc99fdc4bdb68ef248c16da0148dce61a639/lean-toolchain)
- [Factorization systems](https://github.com/ivankobe/FactorizationSystems/tree/c673cd6a0fdf9dc111477a00a9528f7301813210) · `ivankobe/FactorizationSystems` · [Lean 4.14.0-rc2](https://github.com/ivankobe/FactorizationSystems/blob/c673cd6a0fdf9dc111477a00a9528f7301813210/lean-toolchain)
- [Fibred categories](https://github.com/sinhp/LeanFibredCategories/tree/a58604a389544523aa171daf890386fb8317568b) · `sinhp/LeanFibredCategories` · [Lean 4.4.0-rc1](https://github.com/sinhp/LeanFibredCategories/blob/a58604a389544523aa171daf890386fb8317568b/lean-toolchain)
- [Polynomial functors and interaction trees](https://github.com/Verified-zkEVM/PolyFun/tree/f6eebb367f2a35a3940c5f6b09e802e49e2e3e04) · `Verified-zkEVM/PolyFun` · [Lean 4.36.0](https://github.com/Verified-zkEVM/PolyFun/blob/f6eebb367f2a35a3940c5f6b09e802e49e2e3e04/lean-toolchain)
- [A-infinity categories](https://github.com/marco-david/ainfinity-lean/tree/709754e62ea4cd4f207d22f19987064892858848) · `marco-david/ainfinity-lean` · [Lean 4.35.0](https://github.com/marco-david/ainfinity-lean/blob/709754e62ea4cd4f207d22f19987064892858848/lean-toolchain)
- [Bridgeland stability](https://github.com/mattrobball/BridgelandStability/tree/b858822408838e40cf5077aea233dc1dc660c461) · `mattrobball/BridgelandStability` · [Lean 4.33.0](https://github.com/mattrobball/BridgelandStability/blob/b858822408838e40cf5077aea233dc1dc660c461/lean-toolchain)
- [Categorical differential geometry](https://github.com/peabrainiac/lean-catdg/tree/1ee4a2614b033dd1b4aded95759eb31eb9b0fbf4) · `peabrainiac/lean-catdg` · [Lean 4.29.0](https://github.com/peabrainiac/lean-catdg/blob/1ee4a2614b033dd1b4aded95759eb31eb9b0fbf4/lean-toolchain)
- [Directed topology](https://github.com/Dominique-Lawson/Directed-Topology-Lean-4/tree/009529606c66d37ef93b4b81b8587f71ce4d2c56) · `Dominique-Lawson/Directed-Topology-Lean-4` · [Lean 4.6.0-rc1](https://github.com/Dominique-Lawson/Directed-Topology-Lean-4/blob/009529606c66d37ef93b4b81b8587f71ce4d2c56/lean-toolchain)
- [Higher category theory](https://github.com/mariovagomarzal/higher_category_theory/tree/0b24e2d7cfdec04e27a8b445abc8b8147282fe86) · `mariovagomarzal/higher_category_theory` · [Lean 4.33.1](https://github.com/mariovagomarzal/higher_category_theory/blob/0b24e2d7cfdec04e27a8b445abc8b8147282fe86/lean-toolchain)
- [Homotopy type theory in Lean](https://github.com/sinhp/HoTTLean/tree/8a89f6d102155053debdf70b0df184033cd9e184) · `sinhp/HoTTLean` · [Lean 4.25.0-rc2](https://github.com/sinhp/HoTTLean/blob/8a89f6d102155053debdf70b0df184033cd9e184/lean-toolchain)
- [Infinity-cosmos theory](https://github.com/emilyriehl/infinity-cosmos/tree/d5b7e3ca91c8fe51cacbdf580d7e39ead4945ec6) · `emilyriehl/infinity-cosmos` · [Lean 4.34.0-rc1](https://github.com/emilyriehl/infinity-cosmos/blob/d5b7e3ca91c8fe51cacbdf580d7e39ead4945ec6/lean-toolchain)
- [Model categories of topological spaces and simplicial sets](https://github.com/joelriou/topcat-model-category/tree/6c0c356fea469689fe76baeb47ba773460dfacee) · `joelriou/topcat-model-category` · [Lean 4.25.0-rc2](https://github.com/joelriou/topcat-model-category/blob/6c0c356fea469689fe76baeb47ba773460dfacee/lean-toolchain)
- [Property F and weak integrality of modular tensor categories](https://github.com/project-numina/mtc/tree/6f02d2142abf718232756a3f079c8c59e44e768e) · `project-numina/mtc` · [Lean 4.35.0](https://github.com/project-numina/mtc/blob/6f02d2142abf718232756a3f079c8c59e44e768e/lean-toolchain)

[↑ Top](#overview)

<a name="higher"></a>

## Higher categories and homotopy · 高阶范畴与同伦

- [A-infinity categories](https://github.com/marco-david/ainfinity-lean/tree/709754e62ea4cd4f207d22f19987064892858848) · `marco-david/ainfinity-lean` · [Lean 4.35.0](https://github.com/marco-david/ainfinity-lean/blob/709754e62ea4cd4f207d22f19987064892858848/lean-toolchain)
- [Higher category theory](https://github.com/mariovagomarzal/higher_category_theory/tree/0b24e2d7cfdec04e27a8b445abc8b8147282fe86) · `mariovagomarzal/higher_category_theory` · [Lean 4.33.1](https://github.com/mariovagomarzal/higher_category_theory/blob/0b24e2d7cfdec04e27a8b445abc8b8147282fe86/lean-toolchain)
- [Infinity-cosmos theory](https://github.com/emilyriehl/infinity-cosmos/tree/d5b7e3ca91c8fe51cacbdf580d7e39ead4945ec6) · `emilyriehl/infinity-cosmos` · [Lean 4.34.0-rc1](https://github.com/emilyriehl/infinity-cosmos/blob/d5b7e3ca91c8fe51cacbdf580d7e39ead4945ec6/lean-toolchain)
- [Model categories of topological spaces and simplicial sets](https://github.com/joelriou/topcat-model-category/tree/6c0c356fea469689fe76baeb47ba773460dfacee) · `joelriou/topcat-model-category` · [Lean 4.25.0-rc2](https://github.com/joelriou/topcat-model-category/blob/6c0c356fea469689fe76baeb47ba773460dfacee/lean-toolchain)
- [Homotopy type theory](https://github.com/rzrn/ground_zero/tree/2cbca29485c2e6f420c120365e00fe3b70db3acf) · `rzrn/ground_zero` · [Lean 4.28.0](https://github.com/rzrn/ground_zero/blob/2cbca29485c2e6f420c120365e00fe3b70db3acf/lean-toolchain)
- [Homotopy type theory in Lean](https://github.com/sinhp/HoTTLean/tree/8a89f6d102155053debdf70b0df184033cd9e184) · `sinhp/HoTTLean` · [Lean 4.25.0-rc2](https://github.com/sinhp/HoTTLean/blob/8a89f6d102155053debdf70b0df184033cd9e184/lean-toolchain)

[↑ Top](#overview)

<a name="semantics"></a>

## Computability and program logic · 可计算性与程序逻辑

- [Iris separation logic](https://github.com/leanprover-community/iris-lean/tree/5cbc794e9c0e1ad557bdc2016f07f39c25777728) · `leanprover-community/iris-lean` · [Lean 4.29.0](https://github.com/leanprover-community/iris-lean/blob/5cbc794e9c0e1ad557bdc2016f07f39c25777728/lean-toolchain)
- [Probabilistic separation logic](https://github.com/edwin1729/bppl-logic/tree/b3b3c8745adf6417de14830182d54fc6dbf957e4) · `edwin1729/bppl-logic` · [Lean 4.28.0](https://github.com/edwin1729/bppl-logic/blob/b3b3c8745adf6417de14830182d54fc6dbf957e4/lean-toolchain)
- [Turing jumps and definability](https://github.com/deancureton/TuringJump/tree/a36f5b3e04f88cc7febc1432ed698d73374dd4c8) · `deancureton/TuringJump` · [Lean 4.36.0](https://github.com/deancureton/TuringJump/blob/a36f5b3e04f88cc7febc1432ed698d73374dd4c8/lean-toolchain)
- [Concurrent programs and partially ordered multisets](https://github.com/zilberstein/pomsets-with-formulae/tree/2cbc9a17ab634218282ea1655da0018ad3d3e0ae) · `zilberstein/pomsets-with-formulae` · [Lean 4.32.2](https://github.com/zilberstein/pomsets-with-formulae/blob/2cbc9a17ab634218282ea1655da0018ad3d3e0ae/lean-toolchain)
- [Cryptids · Turing machine encodings of conjectures and Busy Beaver](https://github.com/google-deepmind/cryptids/tree/b4d84c3c5a9561a5b5eaac611262014a367e8446) · `google-deepmind/cryptids` · [Lean 4.35.0-rc4](https://github.com/google-deepmind/cryptids/blob/b4d84c3c5a9561a5b5eaac611262014a367e8446/lean-toolchain)
- [Domain theory](https://github.com/zilberstein/domain-theory/tree/aa19c4458402ece39ff9b2d100ce392498a34baf) · `zilberstein/domain-theory` · [Lean 4.36.0](https://github.com/zilberstein/domain-theory/blob/aa19c4458402ece39ff9b2d100ce392498a34baf/lean-toolchain)
- [Event structures and reversibility](https://github.com/vikraman/event-structures/tree/4174ba874668f2b86fd1fa7879b8ba771794f72d) · `vikraman/event-structures` · [Lean 4.28.1](https://github.com/vikraman/event-structures/blob/4174ba874668f2b86fd1fa7879b8ba771794f72d/lean-toolchain)
- [Existential rules](https://github.com/monsterkrampe/Existential-Rules-in-Lean/tree/da214448e82186aa6f6a853c9e9f59c08be54c59) · `monsterkrampe/Existential-Rules-in-Lean` · [Lean 4.34.0](https://github.com/monsterkrampe/Existential-Rules-in-Lean/blob/da214448e82186aa6f6a853c9e9f59c08be54c59/lean-toolchain)
- [Quantum Hoare logic](https://github.com/alexjgreig/QHL-Lean/tree/0e4375878eabb279accceecbb782af4625158020) · `alexjgreig/QHL-Lean` · [Lean 4.16.0-rc2](https://github.com/alexjgreig/QHL-Lean/blob/0e4375878eabb279accceecbb782af4625158020/lean-toolchain)
- [Scott models](https://github.com/catskillsresearch/scott_models/tree/14292b855c6e7286716c429838a5581356a723b6) · `catskillsresearch/scott_models` · [Lean 4.33.0](https://github.com/catskillsresearch/scott_models/blob/14292b855c6e7286716c429838a5581356a723b6/lean-toolchain)
- [Simply typed lambda calculus](https://github.com/amarmaduke/lean-stlc/tree/28e48dbf68b43cb4d32e9f060a5626b8ea1ffc29) · `amarmaduke/lean-stlc` · [Lean 4.26.0](https://github.com/amarmaduke/lean-stlc/blob/28e48dbf68b43cb4d32e9f060a5626b8ea1ffc29/lean-toolchain)
- [Substitution and binding](https://github.com/amarmaduke/lean-subst/tree/6c58747db14e9e33ebc4ff6fb46a31d7612e5b7c) · `amarmaduke/lean-subst` · [Lean 4.35.0](https://github.com/amarmaduke/lean-subst/blob/6c58747db14e9e33ebc4ff6fb46a31d7612e5b7c/lean-toolchain)

[↑ Top](#overview)
