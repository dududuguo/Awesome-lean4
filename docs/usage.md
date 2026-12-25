# Using Awesome Lean 4 · 使用说明

[Awesome Lean 4](../README.md) · [中文目录](../README_zh.md) · [按团队查找](teams.md) · [收录规范](../CONTRIBUTING.md)

| I want to… | 从这里开始 |
| --- | --- |
| Browse a research area | 打开[分类目录](../README_zh.md)，例如[概率与统计](probability.md) → [随机矩阵](probability.md#random-matrices) |
| Find a team or a problem | 看[团队索引](teams.md)、[Erdős 题集](collections.md#erdos)或[数学竞赛](collections.md#competitions) |
| See how a lemma is used | [按用途找引理](examples.md)，对照声明和同一版本中的实际调用 |
| Search by keyword or Lean version | [离线搜索](#catalog) |
| Find a lemma from its hypotheses and conclusion | [按前提和结论搜源码](#lemmas) · [完整示例](lemmas.md) |
| Choose a Lean MCP server | [按用途查找 MCP 工具](mcp.md) · [搜索命令](#mcp) |
| Connect an AI agent | [读取 JSON 索引](#agents) |

**Browsing needs no setup.** Each project title opens a source snapshot. Its Lean version links to the toolchain file. Selected results link to individual declarations.

直接浏览无需安装工具。点项目标题可打开固定提交，点 Lean 版本可查看工具链，点定理名可跳到源码行。不同子项目可能使用不同版本。

<a name="catalog"></a>

## Search the catalog · 离线搜索

Run these commands from the repository root with Python 3.9 or later. Catalog search uses only the standard library and prints JSON.

在仓库根目录运行下列命令。目录搜索只需 Python 3.9 及以上版本，支持中英文关键词，结果为 JSON。

```sh
python code/awesome.py 随机矩阵 --kind projects
python code/awesome.py --kind examples 中心化
python code/awesome.py Levent Alpöge abc --kind links
python code/awesome.py plasma erdos 173
python code/awesome.py --area concentration --kind links --limit 5
python code/awesome.py 次高斯 --lean 4.29.1
```

| Option | 用途 |
| --- | --- |
| `--list-topics` | 查看领域和方向的 ID、中英文名称及别名 |
| `--topic probability` | 按一级领域查找，包含跨领域项目 |
| `--area random-matrices` | 按细分方向查找，也接受完整的中文或英文方向名 |
| `--owner anthropics` | 按 GitHub 所有者或团队名筛选 |
| `--lean 4.29.1` | 精确匹配版本，候选版须带 `-rcN` 后缀 |
| `--kind projects` | 每个项目根目录返回一条记录 |
| `--kind links` | 只返回已收录的声明链接 |
| `--kind examples` | 只返回带调用示例的声明。点 `url` 看声明，点 `example.url` 看调用 |
| `--limit 5` | 最多返回五条结果 |

By default, a match returns selected declarations when available and otherwise the project. An empty list of selected links tells you only that the catalog has no matching pick.

默认优先返回匹配的精选声明，其次返回项目。若只找到项目，可以继续查源码里的中间引理。

<a name="lemmas"></a>

## Search source files · 按前提和结论搜源码

The optional [lemma search](../code/find_lemmas.py) uses [lean-local-search-mcp](https://github.com/dududuguo/lean-local-search-mcp).
Follow its setup instructions, then pass the installation directory with `--mcp-dir` or set `LEAN_LOCAL_SEARCH_MCP`.
The examples assume it is installed beside this repository.

假设你已知一组独立随机变量各自有界，想找和的次高斯矩母函数界。把已知条件写成 `--given`，目标结论写成 `--goal`，不必知道引理名。以下示例假设本仓库和已安装的搜索工具位于同一父目录。

**Quick scan · 只下载精选链接指向的文件**

```sh
python code/find_lemmas.py dududuguo/HighDimProb --linked --mcp-dir ../lean-local-search-mcp --given Set.Icc --given iIndepFun --goal CenteredSubGaussianMGF --uses
```

This finds the [sum lemma](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L362) and a [place where it is applied](https://github.com/dududuguo/HighDimProb/blob/c0cb8d9e0ff2c3408c92681eb8bf0232e4673bae/HighDimProb/Concentration/Hoeffding.lean#L503-L506).
Read the full signature before reuse. Here you also need centering, measurability and positivity conditions.

结果里的 `signature` 给出完整声明，`import` 是候选导入模块。`--uses` 按标识符找可能的调用位置。打开调用处，就能看作者如何补齐中心化、可测性和正性条件。[查看这条证明路线](lemmas.md)。

**Broader scan · 搜本地 Git 仓库中的固定快照**

```sh
python code/find_lemmas.py dududuguo/HighDimProb --checkout ../HighDimProb --mcp-dir ../lean-local-search-mcp --path HighDimProb/Concentration --given iIndepFun --goal CenteredSubGaussianMGF --limit 3
```

Use `--checkout` when the project has no selected links or the quick scan misses a result. The local Git repository must contain the indexed commit. Omit `--path` to search the entire project root. For repositories with several projects, pass `--root` with the value from the catalog.

`--checkout` 读取本地 Git 对象，不切换工作分支。`--path` 相对于项目根目录。两种模式都只做源码检索，不运行 Lean。未命中时先减少 `--given` 条件，再换同义符号或扩大范围。

<a name="mcp"></a>

## Lean MCP servers · 查找工具

[Browse by task](mcp.md) or search the [MCP catalog](../data/tools/mcp.json) by tool name, use case or repository owner. These commands search metadata only.

```sh
python code/awesome.py mcp 依赖分析
python code/awesome.py --kind mcp search_shape
python code/awesome.py --kind mcp --owner leanprover
```

`setup` 指向固定版本的配置文档，`entry` 是上游入口，`tools` 列出代表性工具。查询不会安装或启动服务。

<a name="agents"></a>

## For AI agents · 读取 JSON 索引

1. Read [topics.json](../topics.json) for subject IDs, area IDs and aliases.
2. Filter [catalog.json](../catalog.json) by `areas`, `owner` or `lean`. Identify a project by `repo` and `root`. Use `rev` to select the same snapshot.
3. Open `links[].url` for a selected declaration or `url` for the source tree. If present, `links[].example.url` points to an actual use in that snapshot. Check `links[].areas` when a project spans multiple fields.
4. For source search, include `scope` and `indexed_files` with the result. A text match is a candidate. A miss in a few files does not establish absence from the repository.

给 AI 的示例任务可以这样写。

> 从集中不等式方向找独立有界随机变量求和的次高斯矩母函数界。优先查精选声明，再按前提和结论检索候选仓库。返回 Lean 版本、声明名、源码链接、还需补充的假设和一个调用位置。若未命中，请注明查过哪些文件。

<a name="sources"></a>

## Sources and maintenance · 来源与维护

Every morning (Sydney time) the [Upstream sync](../.github/workflows/upstream.yml) workflow runs [code/upstream.py](../code/upstream.py) for two sources: OpenAI (`openai`) and the Our Proof platform at [goldbach.tech](https://www.goldbach.tech/) ([OurGoldbachProofs](https://github.com/OurGoldbachProofs) and [Goldbach-Proofs](https://github.com/Goldbach-Proofs)). It moves their snapshots to the latest commit when every declaration link can be found again, adds their new Lean 4 repositories under [Research papers](collections.md#papers), and opens one pull request per source from `github-actions[bot]` for review. Run it by hand from the Actions tab, or locally with `python code/upstream.py --owner openai` or `python code/upstream.py --owner OurGoldbachProofs --owner Goldbach-Proofs`.

每天早上（悉尼时间）[Upstream sync](../.github/workflows/upstream.yml) 会为两个来源运行 [code/upstream.py](../code/upstream.py)：OpenAI（`openai`）和 Our Proof 平台 [goldbach.tech](https://www.goldbach.tech/)（[OurGoldbachProofs](https://github.com/OurGoldbachProofs) 与 [Goldbach-Proofs](https://github.com/Goldbach-Proofs)）。声明链接都能在新提交中找到时，把快照更新到最新提交；发现新的 Lean 4 仓库时先放进[研究论文](collections.md#papers)；再由 `github-actions[bot]` 按来源各开一个 PR 等待审核。也可在 Actions 页面手动运行。

To follow new batches, subscribe to the [RSS feed](https://raw.githubusercontent.com/dududuguo/Awesome-lean4/main/feed.xml) in any feed reader. It is generated from [CHANGELOG.md](../CHANGELOG.md), one entry per dated batch.

想跟进更新，可在 RSS 阅读器中订阅上面的地址。它由[更新日志](../CHANGELOG.md)生成，每批更新一条。

Project discovery draws on the [Reservoir index](https://github.com/leanprover/reservoir-index/tree/eb0ab9db96136db121cf71a09c793353e4ab33f3), the [Lean community list](https://leanprover-community.github.io/lean_projects.html) and [formalization-corpus](https://github.com/dzackgarza/formalization-corpus/blob/c0ad339d4fc38bd952ad34bc6943c71102e72f97/sources.tsv). Linked projects retain their own licenses.

```sh
python code/awesome.py --readme
python code/awesome.py --check
python -B -m unittest discover -s code
```
