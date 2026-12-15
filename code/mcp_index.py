"""Task-based directory of Lean MCP servers, separate from mathematical snapshots."""

import json
import re

from catalog import ROOT, clean_path, normalize

GROUPS = {
    "search": "Find theorems and source · 定理检索",
    "dependencies": "Trace dependencies · 依赖分析",
    "interactive": "Inspect goals and try tactics · 交互证明",
    "automation": "Check files and automate proofs · 检查与自动化",
    "notebooks": "Notebooks and learning · 笔记本与学习",
    "remote": "Submit proof jobs · 证明任务",
    "adapters": "Aristotle adapters · 第三方适配器",
}
MODES = {"local": "Local / 本地", "hybrid": "Hybrid / 混合", "remote": "Remote / 云端"}


def servers():
    records = json.loads((ROOT / "data/tools/mcp.json").read_text(encoding="utf-8"))
    seen = set()
    for record in records:
        slug, rev, guide = record["repo"], record["rev"], record["guide"]
        path, _, anchor = guide.partition("#")
        if (not re.fullmatch(r"[\w.-]+/[\w.-]+", slug, re.ASCII) or not clean_path(slug)
                or slug.casefold() in seen or not re.fullmatch(r"[0-9a-f]{40}", rev)
                or not clean_path(path) or not path.endswith(".md") or not re.fullmatch(r"L[1-9]\d*", anchor)
                or record["group"] not in GROUPS or record["mode"] not in MODES
                or not record["tools"] or not all(record[k] for k in ("entry", "title", "zh"))):
            raise ValueError(f"Invalid or duplicate MCP record: {slug}")
        seen.add(slug.casefold())
        url = f"https://github.com/{slug}"
        yield {**record, "kind": "mcp", "url": url, "setup": f"{url}/blob/{rev}/{guide}"}


def search_servers(words, owner=None):
    terms = [normalize(word) for word in words]
    for row in servers():
        if owner and normalize(row["repo"].split("/")[0]) != normalize(owner):
            continue
        fields = [row[k] for k in ("repo", "group", "entry", "title", "zh")]
        fields.extend([*row["tools"], GROUPS[row["group"]], MODES[row["mode"]]])
        tokens = [normalize(field) for field in fields]
        if all(any(term in token for token in tokens) for term in terms):
            yield row


def overview(lang):
    """Show every server on both homepages, grouped by the task it supports."""
    rows = list(servers())
    if lang == "zh":
        yield "## Lean MCP 工具"
        yield ""
        yield "点击工具名打开项目，点击用途查看[配置说明和可调用的工具](docs/mcp.md)。"
        yield ""
        yield "| 用途 | MCP 服务 |"
    else:
        yield "## Lean MCP servers"
        yield ""
        yield "Choose a server to open its repository or a task for [setup instructions and available tools](docs/mcp.md)."
        yield ""
        yield "| Task | MCP servers |"
    yield "| --- | --- |"
    for key, title in GROUPS.items():
        en, zh = title.split(" · ", 1)
        label = zh if lang == "zh" else en
        links = " · ".join(f"[{row['repo']}]({row['url']})" for row in rows if row["group"] == key)
        yield f"| **[{label}](docs/mcp.md#{key})** | {links} |"


def directory():
    rows = list(servers())
    lines = [
        "<!-- Generated from data/tools/mcp.json with python code/awesome.py --readme -->",
        "# Lean MCP servers", "",
        "[Awesome Lean 4](../README.md) · [中文目录](../README_zh.md) · [JSON](../data/tools/mcp.json) · [Search](usage.md#mcp)", "",
        "Choose a task, then open **Setup** for the upstream instructions at the indexed commit. "
        "Tool names come from the project documentation or source.", "",
        "按用途选择服务，点 **配置** 查看对应提交的安装说明。混合模式可能使用远程检索，云端服务会接收提交的内容。"
        "收录依据是上游文档或源码，未逐个运行。", "",
    ]
    for key, title in GROUPS.items():
        lines.append(f"- [{title}](#{key})")
    for key, title in GROUPS.items():
        lines.extend(["", f'<a name="{key}"></a>', "", f"## {title}", ""])
        if key == "adapters":
            lines += [
                "Both third-party clients require `ARISTOTLE_API_KEY`. "
                "[Harmonic’s current documentation](https://github.com/harmonic-ai/aristotle/blob/529573063040bb0c2c3f6cf14c8cadf3030ac8d3/README.md#L5) "
                "excludes pure Lean math projects. Check backend compatibility before sending files.",
                "这两个第三方客户端依赖远程接口，当前纯 Lean 任务的兼容性未确认。", "",
            ]
        for row in rows:
            if row["group"] != key:
                continue
            tools = " · ".join(f"`{name}`" for name in row["tools"])
            lines.extend([
                f"- **[{row['repo']}]({row['url']})** · {MODES[row['mode']]} · [Setup / 配置]({row['setup']})",
                f"  - {row['title']} · {row['zh']}",
                f"  - {tools}",
            ])
    return "\n".join(lines) + "\n"
