<!-- Generated from data/tools/mcp.json with python code/awesome.py --readme -->
# Lean MCP servers

[Awesome Lean 4](../README.md) · [中文目录](../README_zh.md) · [JSON](../data/tools/mcp.json) · [Search](usage.md#mcp)

Choose a task, then open **Setup** for the upstream instructions at the indexed commit. Tool names come from the project documentation or source.

按用途选择服务，点 **配置** 查看对应提交的安装说明。混合模式可能使用远程检索，云端服务会接收提交的内容。收录依据是上游文档或源码，未逐个运行。

- [Find theorems and source · 定理检索](#search)
- [Trace dependencies · 依赖分析](#dependencies)
- [Inspect goals and try tactics · 交互证明](#interactive)
- [Check files and automate proofs · 检查与自动化](#automation)
- [Notebooks and learning · 笔记本与学习](#notebooks)
- [Submit proof jobs · 证明任务](#remote)
- [Aristotle adapters · 第三方适配器](#adapters)

<a name="search"></a>

## Find theorems and source · 定理检索

- **[dududuguo/lean-local-search-mcp](https://github.com/dududuguo/lean-local-search-mcp)** · Local / 本地 · [Setup / 配置](https://github.com/dududuguo/lean-local-search-mcp/blob/9d118d821956238a829732675dc28c3d07493752/README.md#L45)
  - Local theorem search by premise, conclusion or type shape · 按前提、结论或类型结构查本地仓库，定位可复用的引理
  - `search_theorems` · `search_shape` · `theorem_card` · `trace_path`
- **[lean-explore/lean-explore](https://github.com/lean-explore/lean-explore)** · Hybrid / 混合 · [Setup / 配置](https://github.com/lean-explore/lean-explore/blob/6cfbc6303a1992169003c53323d5adfa514c1e0a/docs/mcp-server.md#L44)
  - Find a result by description, then retrieve its source and dependencies · 用自然语言找定理，再查源码和依赖，可选本地索引或托管 API
  - `search_summary` · `get_source_link` · `get_dependencies`
- **[BeaconLight-Research/beaconlight-math-mcp](https://github.com/BeaconLight-Research/beaconlight-math-mcp)** · Hybrid / 混合 · [Setup / 配置](https://github.com/BeaconLight-Research/beaconlight-math-mcp/blob/03b625cbf0c66cb1c20f9251cb594b993101ca78/README.md#L27)
  - Search BeaconLight preprints and Lean theorems, with signatures, source paths and line numbers · 检索 BeaconLight 的预印本和 Lean 定理，查看声明签名、文件路径与行号
  - `search_lean_theorems` · `search_papers` · `get_paper`
- **[CriticalLine/lean-mathlib-docs-mcp](https://github.com/CriticalLine/lean-mathlib-docs-mcp)** · Local / 本地 · [Setup / 配置](https://github.com/CriticalLine/lean-mathlib-docs-mcp/blob/313e56f327c50716ca2dd24978abf1a2d3f624d7/README.md#L74)
  - Look up Mathlib notation and names in a documentation index · 按符号、名称检索 Mathlib 文档，按结论搜索需额外的 docgen 数据
  - `search_declaration` · `search_by_notation` · `search_by_conclusion`
- **[StatLean/Stoogle](https://github.com/StatLean/Stoogle)** · Local / 本地 · [Setup / 配置](https://github.com/StatLean/Stoogle/blob/9adeabbeb23da0bba7942daa166ba3c54acd3bc9/README.md#L27)
  - Search the StatLean statistics library in natural language · 用自然语言检索 StatLean 统计学定理和声明
  - `search_theorems` · `get_declaration` · `corpus_info`
- **[magicknight/lean-pathfinder](https://github.com/magicknight/lean-pathfinder)** · Local / 本地 · [Setup / 配置](https://github.com/magicknight/lean-pathfinder/blob/b818cae38c31bd08c2dd5860a820cfc7a82e665e/README.md#L109)
  - Search across paper formalizations and extract a declaration with its dependencies · 跨论文检索声明与证明，提取目标声明及其依赖
  - `fp_search_decls` · `fp_search_proofs` · `fp_slice_decl`
- **[Archerkattri/mathlas](https://github.com/Archerkattri/mathlas)** · Hybrid / 混合 · [Setup / 配置](https://github.com/Archerkattri/mathlas/blob/30c7e70d268860807b5f700d7ff0972c6eff5e8d/README.md#L41)
  - Look up Lean names via Loogle and LeanSearch, then check candidates locally · 用 Loogle 和 LeanSearch 查正式名称，在本地检查候选证明
  - `search_formal_math` · `verify_formal`

<a name="dependencies"></a>

## Trace dependencies · 依赖分析

- **[optsuite/lean-tools-mcp](https://github.com/optsuite/lean-tools-mcp)** · Hybrid / 混合 · [Setup / 配置](https://github.com/optsuite/lean-tools-mcp/blob/f18fc1b1b0b5164409d245ade0b525d5421af949/README.md#L119)
  - Analyze theorem dependencies in one file and export module declarations · 分析文件内的定理依赖图，导出模块声明，聚合多种搜索服务
  - `lean_analyze_deps` · `lean_export_decls` · `lean_unified_search`
- **[iiis-lean/lean-mcp-toolkit](https://github.com/iiis-lean/lean-mcp-toolkit)** · Hybrid / 混合 · [Setup / 配置](https://github.com/iiis-lean/lean-mcp-toolkit/blob/edf1d0ebaf06e7c71d1620fe705f29a1ecf1ab3c/README.md#L139)
  - Locate declarations or inspect goals with configurable tools and search backends · 定位声明、查看目标并选配检索后端，工具别名随配置变化
  - `declarations.locate` · `lsp.goal` · `repo_nav.local_decl.find`
- **[Knuckles-Team/lean-mcp](https://github.com/Knuckles-Team/lean-mcp)** · Local / 本地 · [Setup / 配置](https://github.com/Knuckles-Team/lean-mcp/blob/fc5a729411714cf5c10dc296f35fafb2754bb02e/README.md#L53)
  - Extract declaration and import edges and check declarations against the project toolchain · 提取声明依赖与模块导入关系，按项目工具链检查声明
  - `lean_extract` · `lean_check_statement`

<a name="interactive"></a>

## Inspect goals and try tactics · 交互证明

- **[oOo0oOo/lean-lsp-mcp](https://github.com/oOo0oOo/lean-lsp-mcp)** · Hybrid / 混合 · [Setup / 配置](https://github.com/oOo0oOo/lean-lsp-mcp/blob/7932203d79db213852db215835bd79c943bb99b0/README.md#L27)
  - Inspect Lean goals, diagnostics and references, or query Mathlib search services · 查看当前目标、报错和引用位置，也可调用 Loogle、LeanSearch 等服务
  - `lean_goal` · `lean_diagnostic_messages` · `lean_references` · `lean_loogle` · `lean_leansearch`
- **[leanprover/lean-beam](https://github.com/leanprover/lean-beam)** · Local / 本地 · [Setup / 配置](https://github.com/leanprover/lean-beam/blob/af3ebb9e7a45ce788762ce1739c5bd0ec165c647/docs/SETUP.md#L720)
  - Try changes at a proof position in a shared Lean Beam workspace (experimental) · 在共享 Lean Beam 工作区中查看目标、试跑局部修改，MCP 接口处于实验阶段
  - `lean_run_at` · `lean_goals` · `lean_sync`
- **[epfl-lara/LeanProbe](https://github.com/epfl-lara/LeanProbe)** · Local / 本地 · [Setup / 配置](https://github.com/epfl-lara/LeanProbe/blob/3e5c9b5cc543d988700cf5747d79ea6d553b95f9/README.md#L32)
  - Retry a declaration or branch a tactic search from a saved proof state · 复用 LeanInteract 会话，反复检查同一定理或从指定状态尝试不同策略
  - `lean_check_target` · `lean_proof_state` · `lean_tactic`
- **[jcreinhold/lean-host-mcp](https://github.com/jcreinhold/lean-host-mcp)** · Local / 本地 · [Setup / 配置](https://github.com/jcreinhold/lean-host-mcp/blob/7d7d4f8bf762ca0b00d4af86b41d50b5b0f76089/README.md#L15)
  - Share a Lean worker across sessions and try tactics in memory · 多个会话共用 Lean 进程，在内存里试策略、找引用、检查声明
  - `lean_trial` · `lean_lookup` · `lean_verify`
- **[r-irbe/lean4-lsp-mcp](https://github.com/r-irbe/lean4-lsp-mcp)** · Hybrid / 混合 · [Setup / 配置](https://github.com/r-irbe/lean4-lsp-mcp/blob/18d444ccd51742f4da10634f0f96ac8c00103d15/README.md#L23)
  - Inspect goals, search for counterexamples and navigate .ilean references · 读取目标，尝试寻找反例，并通过 .ilean 文件查引用
  - `lean_goal` · `lean_counterexample_search` · `lean_decl_references`
- **[RIvance/lean4-mcp](https://github.com/RIvance/lean4-mcp)** · Local / 本地 · [Setup / 配置](https://github.com/RIvance/lean4-mcp/blob/b749d9ca766e97020563e9ee72a7f0bbbddd690e/README.md#L47)
  - Open and edit a Lean document through a Rust language-server proxy · 通过 Rust 代理打开或修改 Lean 文档，查看报错和证明状态
  - `open_file` · `get_goal_state` · `apply_edit`
- **[richard-schmidt/LeanMCP](https://github.com/richard-schmidt/LeanMCP)** · Local / 本地 · [Setup / 配置](https://github.com/richard-schmidt/LeanMCP/blob/8440eec22385eb8d0b6d4c61386e2c7065af6f12/README.md#L105)
  - Try several tactics at one line and search in-scope lemmas in Termux · 在 Termux 上比较同一位置的多个策略，查当前作用域内的引理
  - `lean_try` · `lean_search` · `lean_check`

<a name="automation"></a>

## Check files and automate proofs · 检查与自动化

- **[padieul/lean-proof-auto-mcp](https://github.com/padieul/lean-proof-auto-mcp)** · Local / 本地 · [Setup / 配置](https://github.com/padieul/lean-proof-auto-mcp/blob/8d829ecf8e25ac7597fd5cc41b043a40aa404ec1/README.md#L43)
  - Rank proof targets and test aesop or grind with different hints · 为待证目标排序，用不同提示测试 aesop 和 grind
  - `rank_targets` · `probe` · `search_automated_proof`
- **[Linyxus/lean4check](https://github.com/Linyxus/lean4check)** · Local / 本地 · [Setup / 配置](https://github.com/Linyxus/lean4check/blob/760ecb9632aaa74431ac57813eda79118b7217bc/README.md#L5)
  - Check a Lean file and return formatted diagnostics · 检查一个 Lean 文件并返回整理后的诊断信息
  - `check`
- **[HyoAkira/lean-mcp](https://github.com/HyoAkira/lean-mcp)** · Local / 本地 · [Setup / 配置](https://github.com/HyoAkira/lean-mcp/blob/cbbf4f889d69c96d74b3611af29f26369107d878/README.md#L92)
  - Compile a Lean snippet in a local Lake workspace and return structured diagnostics · 在本地 Lake 项目中编译代码片段并返回结构化诊断
  - `lean_check`

<a name="notebooks"></a>

## Notebooks and learning · 笔记本与学习

- **[Verilean/xeus-lean](https://github.com/Verilean/xeus-lean)** · Local / 本地 · [Setup / 配置](https://github.com/Verilean/xeus-lean/blob/3206fadace3960ed5b566cf17492acf959c136d3/README.md#L183)
  - Evaluate Lean code and inspect or edit Jupyter notebook cells · 运行 Lean 片段、搜索项目并读写 Jupyter 笔记本单元格
  - `lean_eval` · `project_search` · `notebook_edit`
- **[wxyshihxs/lean4-mcp](https://github.com/wxyshihxs/lean4-mcp)** · Local / 本地 · [Setup / 配置](https://github.com/wxyshihxs/lean4-mcp/blob/5130f9b62d0ae1582995f9d8d44ba4d8b187313c/README.md#L18)
  - Inspect proof outlines, convert notation and explore tactic examples · 从源码提取证明大纲、转换符号并查看策略示例，适合学习 Lean
  - `visualize_proof_outline` · `convert_lean_unicode` · `explain_lean_tactic`

<a name="remote"></a>

## Submit proof jobs · 证明任务

- **[AxiomMath/axle-mcp-server](https://github.com/AxiomMath/axle-mcp-server)** · Remote / 云端 · [Setup / 配置](https://github.com/AxiomMath/axle-mcp-server/blob/d99b79a177c01f1dbff73acc514f43c9133ccdcd/README.md#L9)
  - Verify Lean code or extract unfinished goals through AXLE (API key) · 通过 AXLE 检查 Lean 代码或提取未完成的目标，需要 API 密钥
  - `verify_proof` · `sorry2lemma`
- **[Axiomatic-AI/ax-prover-base-mcp](https://github.com/Axiomatic-AI/ax-prover-base-mcp)** · Remote / 云端 · [Setup / 配置](https://github.com/Axiomatic-AI/ax-prover-base-mcp/blob/5ade6ba077f7f2e10abcd6a64f124a69fe2bc6ca/README.md#L5)
  - Submit Mathlib builds or theorem-proving jobs and poll their status (GitHub OAuth) · 提交含 Mathlib 的编译或证明任务并查询状态，使用 GitHub OAuth
  - `lean4_build` · `lean4_prove_theorems` · `lean4_get_job_status`
- **[sandraschi/leanforge-mcp](https://github.com/sandraschi/leanforge-mcp)** · Hybrid / 混合 · [Setup / 配置](https://github.com/sandraschi/leanforge-mcp/blob/d5d2fa6f3b9f6009701bb719ac0c4aca946eacd8/README.md#L50)
  - Track asynchronous proof attempts using configurable model providers · 用可配置的模型后端搜索证明、查看每次尝试，使用云模型时会发送内容
  - `submit_theorem` · `list_attempts` · `get_proof_status`

<a name="adapters"></a>

## Aristotle adapters · 第三方适配器

Both third-party clients require `ARISTOTLE_API_KEY`. [Harmonic’s current documentation](https://github.com/harmonic-ai/aristotle/blob/529573063040bb0c2c3f6cf14c8cadf3030ac8d3/README.md#L5) excludes pure Lean math projects. Check backend compatibility before sending files.
这两个第三方客户端依赖远程接口，当前纯 Lean 任务的兼容性未确认。

- **[gleachkr/aristotle-mcp](https://github.com/gleachkr/aristotle-mcp)** · Remote / 云端 · [Setup / 配置](https://github.com/gleachkr/aristotle-mcp/blob/aeb6c82e957ce9dca17a338574490f61ebf34901/README.md#L5)
  - Third-party Aristotle adapter for Lean snippets and informal problems · 第三方 Aristotle 适配器，支持提交 Lean 片段和非形式化问题
  - `prove_lean_code` · `prove_informal` · `get_project_status`
- **[septract/lean-aristotle-mcp](https://github.com/septract/lean-aristotle-mcp)** · Remote / 云端 · [Setup / 配置](https://github.com/septract/lean-aristotle-mcp/blob/e53a7ffb856c53d1e85166668af89fe4175a4898/README.md#L24)
  - Third-party Aristotle adapter for asynchronous file and formalization jobs · 第三方 Aristotle 适配器，支持提交文件、形式化任务及轮询
  - `prove_file` · `formalize` · `check_prove_file`
