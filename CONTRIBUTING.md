# Add your Lean 4 project · 提交你的仓库

[Browse the index](README.md) · [中文目录](readme_zh.md) · [Usage guide](docs/usage.md) · [MIT License](LICENSE)

**One JSON edit is enough.** Open a pull request for your own repository or a
project you found useful. The maintainer reviews each submission by hand and
regenerates the index. No Lean build, audit report or generated pages are needed.

**只改一个分类 JSON 文件就能投稿。** 欢迎作者自荐，也欢迎推荐别人的项目。
维护者逐条人工审核，手动更新目录。无需编译 Lean、提交审计报告或修改生成的页面。

## Submit a pull request · 提交 PR

1. Pick an area from the [index](README.md). Its page links to the right file in
   [data/](data/). The part after `#` in the area link is its ID.
   从[中文目录](readme_zh.md)点进研究方向，页面顶部有分类文件链接。
   例如[集中不等式](docs/probability.md#concentration)对应
   [data/probability.json](data/probability.json)，方向 ID 是 `concentration`。
2. On GitHub, open the JSON file and click the pencil. Add one object inside the
   array, separated by a comma, or update the existing record for the same project.
   在 GitHub 点铅笔编辑，把条目放进最外层数组，相邻条目用英文逗号隔开。
   已有相同仓库和子目录时，直接修改原条目。
3. Propose the edit and open a PR. Link to the repository and say what another
   person could reuse. A specific theorem or example link is welcome.
   提交修改并发起 PR，附上仓库链接，一句话说清楚能复用什么。可以额外贴一个引理或调用示例。

### Example · 最小示例

This existing [learning theory entry](data/learning.json) shows the five fields.
Replace the values with your own. 以下是已收录的条目，复制格式后请换成自己的信息。

```json
{
  "areas": ["learning-theory"],
  "repo": "itsalissonsilva/lean-ml",
  "title": "Machine learning",
  "rev": "1c14e7448283733ee4f32d73bda42addd47cd6d0",
  "lean": "4.30.0-rc1"
}
```

Use the full 40-character commit SHA for `rev`. Copy `lean` from the same
commit's `lean-toolchain`, dropping the `leanprover/lean4:v` prefix.
For a nested Lean project, also specify its `root`, such as `"root": "lean"`.

`rev` 填完整的 40 位提交哈希，`lean` 填同一提交中 `lean-toolchain` 的版本号。
如果工具链文件在子目录里，另填 `root`，例如 `lean/lean-toolchain` 对应 `"root": "lean"`。

The [MIT License](LICENSE) covers contributions to this index. Linked projects
retain their own licenses. 本索引采用 MIT 许可证，收录的上游项目各自保留原有许可。

## What belongs here

Start with the search a reader would make. Include a public Lean 4 project
when its mathematical subject and source are clear. A snapshot with a short
title and a useful category is enough. Add direct links for especially useful
theorems or lemmas. No build or proof audit is required.

The [Reservoir index](https://github.com/leanprover/reservoir-index/tree/eb0ab9db96136db121cf71a09c793353e4ab33f3),
the [Lean community list](https://leanprover-community.github.io/lean_projects.html)
and [formalization-corpus](https://github.com/dzackgarza/formalization-corpus/blob/c0ad339d4fc38bd952ad34bc6943c71102e72f97/sources.tsv)
helped identify projects. Use the upstream repository to check its subject,
Lean version and source locations. The indexed revision can lag behind the default branch.

## Choose a subject and research area

The [topic tree](topics.json) supplies the English and Chinese navigation.
Run `python code/awesome.py --list-topics` to see the IDs. Each subject has a file
under [data](data/). Within it, each record lists one or more research areas.

- Use the most specific primary area first. It must belong to the subject file.
- Cross-list by adding more area IDs to the same record. For example, Erdős 173
  appears under `incidence`, `coloring` and `erdos` with one entry in
  [geometry.json](data/geometry.json).
- A declaration inherits the project's areas. Give it a narrower `areas` list
  if only some apply. For instance, OpenAI's Mahler result belongs in convex
  geometry and its treewidth results belong in graph theory.
- Add a direction to `topics.json` when no existing area fits. Pick a stable,
  globally unique lowercase slug, English and Chinese titles, and optional
  `aliases` for common search terms. Include the first entry in the same change.

## Optional details for a snapshot

1. Search for the repository and project root before adding a record.
2. Set `repo` to the GitHub owner and repository, `title` to a short mathematical
   description, `rev` to the full commit hash and `lean` to the version in
   `lean-toolchain` at that commit. Preserve release candidate suffixes.
3. If needed, set `root` to the directory containing `lean-toolchain` and `entry`
   to a more useful source directory. Both paths start at the repository root.
   Use one record per repository and root. A repository can contain several Lake
   projects, as in [Anthropic’s formal-math](https://github.com/anthropics/formal-math).
4. Add optional `keywords` for aliases, Chinese names, people or problem numbers.
   A `links` item has a short `title`, the qualified `decl`, a repository-relative
   `source` such as `Solution.lean#L26`, and optional `keywords`. Recheck every
   line when changing the revision. Link the solution rather than a challenge stub.
   To show a [reuse example](docs/examples.md), add an optional `example` object
   with the task in English (`title`) and Chinese (`zh`), one of the declaration’s
   area IDs (`area`) and a second `source` pointing to the call at the same commit.
   Look for the line that supplies arguments or rewrites a goal. A mention in a
   comment or a `#check` command gives less information.

## Manual review · 维护者手动审核

Review the project link, subject, commit and toolchain. If the entry includes
specific results, inspect the linked lines. After accepting a submission, refresh
the generated pages and JSON locally. The [usage guide](docs/usage.md) is maintained separately.

维护者确认项目、方向、快照和版本后，在包含该条目改动的分支上手动运行以下命令，再提交生成的目录。

```sh
python code/awesome.py --readme
python code/awesome.py --check
python -B -m unittest discover -s code
```

## Reading search results

- The [JSON catalog](catalog.json) contains one record per project root. Its
  `url` opens a pinned source tree, `toolchain` opens the version file and
  `links[].url` opens a declaration. Empty `links` means no declaration was selected.
- The CLI matches all words within a project and a single declaration at a time.
  It returns matching declarations when present and otherwise the project.
  Use `--kind projects` to get one row per root or `--kind links` to require a line link.
  Add `--owner`, `--topic`, `--area`, `--lean` or `--limit` to narrow the result.
  For example, `python code/awesome.py --area random-matrices --kind projects`
  includes all cross-listed projects. The `category` field identifies the
  primary subject. The `areas` field identifies the paths into the topic tree.
- A GitHub owner identifies the host. A mirror, fork and community adaptation may
  share mathematical work. Repository totals count distinct GitHub names.
  The `mirror`, `benchmark` and `statements` labels flag special sources.
