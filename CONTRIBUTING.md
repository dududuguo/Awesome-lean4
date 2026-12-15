# Add your project · 提交你的仓库

```text
请按 https://github.com/dududuguo/Awesome-lean4/blob/main/CONTRIBUTING.md 的格式收录当前仓库，选好分类并附上可复用的定理、引理或 MCP 工具链接，向 dududuguo/Awesome-lean4 提交 PR 后把链接发给我。
```

<details>
<summary>English prompt</summary>

```text
Follow https://github.com/dududuguo/Awesome-lean4/blob/main/CONTRIBUTING.md to list this repository in the right category with links to reusable theorems, lemmas or MCP tools, then open a PR against dududuguo/Awesome-lean4 and return its URL.
```

</details>

## Entry format · 条目格式

- **Lean projects** · 在 [topics.json](topics.json) 选择方向，编辑 [data/](data/) 中对应的学科文件。Use one record per `repo` and `root`. List the primary area first.
- **Snapshot** · `rev` 填完整的提交哈希，`lean` 取同一提交的 `lean-toolchain` 版本。For nested projects, set `root` to the directory containing the toolchain.
- **Lemmas** · 可选填 `links` 和 `example`，分别指向声明与调用行。See [HighDimProb](data/probability.json).
- **Lean MCP** · 在 [data/tools/mcp.json](data/tools/mcp.json) 添加或更新服务、代表性工具和固定版本的配置文档。Use the upstream repository and flag remote services.

只改对应的 JSON 文件，已有条目直接更新。Edit the matching JSON file and open a PR.

[English](README.md) · [中文目录](README_zh.md) · [MIT License](LICENSE) · [Sources](docs/usage.md#sources)
