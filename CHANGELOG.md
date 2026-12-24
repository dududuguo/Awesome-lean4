# Changelog · 更新日志

## 2026-12-25

- 新增 [Our Proof 平台](https://www.goldbach.tech/)的 35 个 Lean 4 仓库：平台主仓 [goldbach-proofs](docs/collections.md#papers)（Agent 领取引理、Lean 核验）、增量证明检查器 [leck](docs/collections.md#libraries)，以及 [OurGoldbachProofs](https://github.com/OurGoldbachProofs) 和 [Goldbach-Proofs](https://github.com/Goldbach-Proofs) 发布的成果，包括有限域上的孪生素数与哥德巴赫、Fouvry–Iwaniec 素数、[孙智伟猜想](docs/number-theory.md#arithmetic)、比尔猜想与广义费马方程、[Erdős 问题 #811 与 #953](docs/collections.md#erdos)、Ben Green 问题 40 与 56，以及《拓扑学公开问题 II》中的七题。[按团队查看](docs/teams.md#our-proof)。
- 新增 13 个近期发布的仓库，包括 Bhavik Mehta 精简的 OpenAI 证明、Elad Hazan 的在线学习与优化库 [LeanRegret](docs/applied.md#optimization)、二维雅可比猜想（次数不超过 404）、正多边形的等分解与四等分、4×4×4 魔方上帝之数下界、[形式化经济学](docs/applied.md#economics)和[博弈论库](docs/applied.md#game-theory)。
- 每日同步工作流改名为 Upstream sync，在 OpenAI 之外新增 Our Proof 平台：由 `github-actions[bot]` 更新两个组织的仓库快照、收录新仓库并按来源各开一个 PR 待审，见[来源与维护](docs/usage.md#sources)。

## 2026-12-21

- 新增 [RSS 订阅](https://raw.githubusercontent.com/dududuguo/Awesome-lean4/main/feed.xml)：每批更新一条，内容取自本更新日志，由 `python code/awesome.py --readme` 生成 [feed.xml](feed.xml)。中英文首页的更新日志旁可直接复制订阅地址。

## 2026-12-20

- 更新 [OpenAI 数学仓库](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/386.md)的快照，新增 12 月 19 日发布的 6 个声明链接：ℚ 上椭圆曲线的 [BSD 秩猜想](docs/number-theory.md#diophantine)、椭圆曲线与数域上阿贝尔簇的 Tate–Shafarevich 群有限性、全局函数域上的完整 BSD 公式，以及有限域上曲面除子的 [Tate 猜想](docs/algebra.md#schemes)（ℚ_ℓ 与 ℤ_ℓ 系数）。
- 新增每日运行的 OpenAI 同步工作流，由 `github-actions[bot]` 更新 OpenAI 仓库快照、收录新的 OpenAI Lean 4 仓库并开 PR 待审，见[来源与维护](docs/usage.md#sources)。
- 新增 17 个仓库：官方 SQLite 绑定 [leansqlite](docs/collections.md#libraries)，以及 16 个围绕 Levent Alpöge 发布内容的 Lean 项目，包括黎曼猜想与狄利克雷 GRH 的精简版、12 月证明的去混淆可读版、[无外力 Navier–Stokes 爆破](docs/analysis.md#fluids)、[怪 4 维球](docs/geometry.md#manifolds)、两个[雅可比猜想反例](docs/algebra.md#polynomial)的形式化，以及基于 Lean 版 GRH 证明或 12 月命题的[后续结果](docs/number-theory.md#zeta)和 [Erdős 问题](docs/collections.md#erdos)。
- 新增 5 个声明链接。中英文首页的新增栏目改为本批仓库，没有新增基准题集时不再显示该行。

## 2026-12-16

- 补入[圈双覆盖](docs/combinatorics.md#graph)、[Walsh 随机积分](docs/probability.md#processes)和 [TorchLean](docs/learning.md#networks)，新增 5 个声明链接和 3 个[调用示例](docs/examples.md)。
- [英文首页](README.md)和[中文首页](README_zh.md)分别列出项目数与仓库数，可按学科展开查看新增项目的源码快照。
- 新增 36 个仓库：Batteries、Aesop、Duper、Lean-auto、LeanHammer、Lean-SMT 等核心库与自动化工具，PutnamBench、miniF2F、ProofNet、CombiBench 和 LeanEuclid 原始仓库等基准，以及四色定理、Calabi 猜想、Hopf 问题、Mandelbrot 集连通性、统计学习理论、ZF 一致性等 25 个研究项目。
- 中英文首页新增目录统计，列出仓库、研究方向、声明链接、调用示例和 Lean MCP 服务的数量。
- 新增 GitHub Actions，在 PR 和推送到 `main` 时检查目录与生成页面。可在 Actions 中手动运行 `Link check` 检查 Markdown 链接。

## 2026-12-15

- 首次收录 425 个 Lean 4 仓库，按 12 个领域、85 个研究方向整理，附源码快照和 Lean 版本。
- 新增 60 个定理和引理的源码链接，其中 17 个附有[实际调用示例](docs/examples.md)。
- 新增[按团队浏览](docs/teams.md)、[关键词搜索和子定理检索](docs/usage.md)及[项目投稿入口](CONTRIBUTING.md)。
- 将检索、目录生成脚本和测试移入 [code/](code/)，中英文首页新增直接查看引理用法的入口。
- 新增 [Lean MCP 工具目录](docs/mcp.md)，按用途收录 26 个服务，支持中英文关键词和工具名检索。
- 中文首页改名为 [README_zh.md](README_zh.md)，投稿页新增可直接交给 Agent 的提示词。
- 中英文首页按用途列出全部 Lean MCP 服务，新增 [BeaconLight 数学检索](docs/mcp.md#search)。
- 中英文首页移除学科名称上的链接，保留各研究方向的直达链接。
- 收录 Levent Alpöge、匿名合作者与 Claude 的 [12 月 14 日 Lean 源码镜像](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92)，覆盖 [15 个项目和 41 份命题](https://math.mit.edu/~drew/alpoge-anon-claude/)，新增 59 个声明链接和 3 个[调用示例](docs/examples.md)。可按 [abc 与 Vojta 猜想](docs/number-theory.md#diophantine)、[扩展黎曼猜想](docs/number-theory.md#zeta)等方向查找。
- 更新 [OpenAI 数学仓库](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/385.md)的快照，新增[比尔猜想](docs/number-theory.md#diophantine)及其推导[费马大定理](docs/number-theory.md#flt)的 4 个声明和 3 个[调用示例](docs/examples.md#number-theory)。
