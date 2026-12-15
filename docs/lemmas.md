# Find an intermediate lemma · 查找中间引理

[All subjects](../README.md) · [中文目录](../readme_zh.md) · [使用说明 / Guide](usage.md#lemmas)

Start with the facts you already have and the next result you need.
The catalog locates candidate projects. The optional source search looks inside
their files, including lemmas that have no entry in this list.

先写出你已经有的假设和下一步需要的结论。即使不知道定理名，也可以用 Lean 符号查找。
例如，已知一组独立的中心化随机变量各自有界，想推出和的次高斯矩母函数界，可以搜
`iIndepFun`、`Set.Icc` 和 `CenteredSubGaussianMGF`。

## Example · 复用路线

| Given · 已有条件 | Goal · 需要的结论 | Source · 声明和用法 |
| --- | --- | --- |
| One centered variable bounded almost surely | Sub-Gaussian MGF with scale (b − a)/2 | [Lemma](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L316-L333) · [Use](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L375-L382) |
| A finite independent family, each centered and bounded almost surely | Sub-Gaussian MGF for the sum | [Sum lemma](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L362-L382) · [Use](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L503-L506) |
| The same bounded, centered summands and a nonnegative threshold | Two-sided Hoeffding bound | [Tail theorem](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L474-L487) · [Use after centering](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L690-L703) |

The table gives search cues. Read the signature for every hypothesis.
For example, the sum lemma also asks for measurability, strictly positive
interval widths and a positive sum of squared half-widths. If you only need the
MGF, stop at the second row. If you have a pointwise bound, look for the
[pointwise variant](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L338).

## Try this search · 运行示例

The [usage guide](usage.md#lemmas) shows both the two-file search and a broader
scan of the concentration directory. 两种检索方式都可以在[使用说明](usage.md#lemmas)中找到。

## For agents · 如何解释结果

- Search for distinctive symbols in the conclusion first. Add `--given` for
  each prerequisite that matters. If no results appear, relax those filters,
  try alternate names or broaden the file scope.
- Compare the signature with your goal. Check the exact types, constants and
  extra hypotheses. The returned import is a candidate based on the module path.
- `--uses` searches identifiers within the scanned files. Open the linked caller
  to inspect arguments and any conversions. These matches can miss tactic-generated
  references or include unrelated occurrences of the same name.
- Report the search scope with every negative result. A miss in two files says
  nothing about other modules. When an elaborated proof is available, inspect
  the constants in the proof term separately from the constants in its type.
  See [Lean’s constant traversal](https://github.com/leanprover/lean4/blob/v4.29.1/src/Lean/Util/FoldConsts.lean).

没有命中只说明当前范围和关键词下没找到。先放宽假设，再换等价表述或扩大搜索范围。
`--uses` 给出疑似调用位置，点开源码能看作者如何传参、补假设和转换类型。
