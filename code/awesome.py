"""Offline search and Markdown generation for Awesome Lean 4 (Python 3.9+)."""

import argparse
import json
import re
import sys

from catalog import AREAS, ROOT, TEAMS, TOPICS, normalize, projects, search
from feed import FEED, atom
from mcp_index import directory as mcp_directory, overview as mcp_overview, search_servers, servers

GENERATED = "<!-- Generated from {} with python code/awesome.py --readme -->"
HEADER = GENERATED.format("topics.json and data/*.json")
README_HEADER = GENERATED.format("highlights.json, topics.json and data/*.json")


def markdown(lines):
    return "\n".join(lines).rstrip() + "\n"


def entry_lines(group, area=None):
    """Keep the math title first. Only show declarations for this direction."""
    def order(p):
        title = p["title"].casefold()
        if area == "erdos":
            match = re.search(r"erdős (\d+)", title)
            return int(match[1]) if match else 0, title
        return (area is not None and p["areas"][0] != area, title)

    for p in sorted(group, key=order):
        slug = p["repo"].removeprefix("https://github.com/")
        version = f"[Lean {p['lean']}]({p['toolchain']})"
        yield f"- [{p['title']}]({p['url']}) · `{slug}` · {version}"
        links = []
        for link in p["links"]:
            if area and area not in link["areas"]:
                continue
            label = f"[{link['title']}]({link['url']})"
            if "example" in link:
                label += f" ([Use / 用法]({link['example']['url']}))"
            links.append(label)
        if links:
            yield "  - " + " · ".join(links)


def subject_page(key, buckets):
    info = TOPICS[key]
    lines = [HEADER, '<a name="overview"></a>', "", f"# {info['title']} · {info['zh']}", "",
             "[All subjects](../README.md) · [中文目录](../README_zh.md) · [By team](teams.md) · [使用说明 / Guide](usage.md)", "",
             f"[Submit a project / 提交项目](../CONTRIBUTING.md) · [data/{key}.json](../data/{key}.json)", ""]
    for slug, area in info["areas"].items():
        lines.append(f"- [{area['title']} · {area['zh']}](#{slug}) ({len(buckets[slug])})")
    for slug, area in info["areas"].items():
        lines.extend(["", f'<a name="{slug}"></a>', "", f"## {area['title']} · {area['zh']}", "",
                      *entry_lines(buckets[slug], slug), "", "[↑ Top](#overview)"])
    return markdown(lines)


def team_page(rows):
    lines = [HEADER, "# Projects by team · 按团队查找", "",
             "[All subjects](../README.md) · [中文目录](../README_zh.md) · [使用说明 / Guide](usage.md)", "",
             "Teams are grouped by GitHub owner. A project can include work from other contributors.", "",
             " · ".join(f"[{name}](#{team_anchor(name)})" for name in TEAMS.values())]
    for owner, name in TEAMS.items():
        group = [p for p in rows if p["owner"].casefold() == owner]
        lines.extend(["", f"## {name}", ""])
        if len(group) <= 10:
            lines.extend(entry_lines(group))
            continue
        subjects = {key: [p for p in group if p["category"] == key] for key in TOPICS}
        lines.append(" · ".join(f"[{TOPICS[k]['title']}](#{owner}-{k})" for k, g in subjects.items() if g))
        for key, members in subjects.items():
            if members:
                lines.extend(["", f'<a name="{owner}-{key}"></a>', "",
                              f"### {TOPICS[key]['title']}", "", *entry_lines(members)])
    return markdown(lines)


def team_anchor(name):
    return name.lower().replace(" ", "-")


def examples_page(rows):
    groups = {}
    for p in rows:
        for link in p["links"]:
            ex = link.get("example")
            if ex:
                subject = AREAS[ex["area"]]["topic"]
                groups.setdefault(subject, []).append((p, link, ex))
    lines = [HEADER, "# Reuse examples · 按用途找引理", "",
             "[All subjects](../README.md) · [中文目录](../README_zh.md) · [搜索更多引理](usage.md#lemmas)", "",
             "Select a Lean name to read its statement. **See use** opens a proof that calls it at the same commit.", "",
             "点声明名看需要满足的假设，点**看用法**看其他证明怎样传参或改写目标。", "",
             " · ".join(f"[{info['title']} / {info['zh']}](#{key})" for key, info in TOPICS.items() if key in groups)]
    for key, info in TOPICS.items():
        if key not in groups:
            continue
        lines.extend(["", f'<a name="{key}"></a>', "", f"## {info['title']} · {info['zh']}", ""])
        for p, link, ex in sorted(groups[key], key=lambda item: item[2]["title"]):
            lines.extend([f"- **{ex['title']}** · {ex['zh']}",
                          f"  - [`{link['decl']}`]({link['url']}) · [See use / 看用法]({ex['url']}) · "
                          f"[{p['project']}]({p['url']}) · [Lean {p['lean']}]({p['toolchain']})"])
    return markdown(lines)


def topic_table(lang):
    header = "| Subject | Research areas |" if lang == "title" else "| 领域 | 研究方向 |"
    yield header
    yield "| --- | --- |"
    for key, info in TOPICS.items():
        page = f"docs/{key}.md"
        links = " · ".join(f"[{a[lang]}]({page}#{slug})" for slug, a in info["areas"].items())
        yield f"| **{info[lang]}** | {links} |"


def catalog_stats(rows, mcp_rows):
    return {
        "projects": len(rows),
        "repos": len({p["repo"].casefold() for p in rows}),
        "areas": len(AREAS),
        "links": sum(len(p["links"]) for p in rows),
        "examples": sum(1 for p in rows for link in p["links"] if link.get("example")),
        "mcp": len(mcp_rows),
    }


def load_highlights(rows):
    """Match owner/repo[/root] to a catalog entry without duplicating snapshot URLs."""
    batch = json.loads((ROOT / "highlights.json").read_text(encoding="utf-8"))
    index = {}
    for p in rows:
        slug = p["repo"].removeprefix("https://github.com/")
        index[f"{slug}/{p['root']}" if p["root"] else slug] = p
    seen = set()
    groups = {}
    for key in ("libraries", "benchmarks", "research"):
        groups[key] = []
        for path, label in batch[key].items():
            if path not in index:
                raise ValueError(f"Unknown project in highlights.json: {path}")
            p = index[path]
            if p["repo"].casefold() in seen:
                raise ValueError(f"Duplicate repository in highlights.json: {path}")
            seen.add(p["repo"].casefold())
            groups[key].append((p, label))
    return batch["date"], groups


def highlight_lines(lang, date, groups):
    zh = lang == "zh"
    total = sum(map(len, groups.values()))
    yield f"## {date} 新增的 {total} 个仓库" if zh else f"## {total} repositories added on {date}"
    yield ""
    for key, label in (("libraries", "个库与自动化工具" if zh else "libraries and automation tools"),
                       ("benchmarks", "个基准题集" if zh else "benchmarks")):
        items = groups[key]
        if not items:
            continue
        links = " · ".join(f"[{name}]({p['url']})" for p, name in items)
        yield f"- **[{len(items)} {label}](docs/collections.md#{key})** · {links}"

    by_topic = {key: [] for key in TOPICS}
    for p, (english, chinese) in groups["research"]:
        by_topic[p["category"]].append(f"[{chinese if zh else english}]({p['url']})")
    count = len(groups["research"])
    summary = f"按学科查看 {count} 个研究项目" if zh else f"Browse {count} research projects by subject"
    yield ""
    yield "<details>"
    yield f"<summary>{summary}</summary>"
    yield ""
    yield "| 学科 | 研究项目 |" if zh else "| Subject | Research projects |"
    yield "| --- | --- |"
    for key, links in by_topic.items():
        if links:
            yield f"| [{TOPICS[key][lang]}](docs/{key}.md) | {' · '.join(links)} |"
    yield ""
    yield "</details>"


def homepage(lang, stats, mcp_rows, highlights):
    teams = " · ".join(f"[{name}](docs/teams.md#{team_anchor(name)})" for name in TEAMS.values())
    if lang == "zh":
        intro = ("**按[学科](#数学领域)浏览 Lean 4 数学库、基准题集和形式化证明。** "
                 "每个条目都附有源码快照和 Lean 版本。可[按关键词或版本检索](docs/usage.md#catalog)，"
                 "也可查看[引理调用示例](docs/examples.md)。")
        counts = ("**{projects}** 个项目 · **{repos}** 个仓库 · **{areas}** 个研究方向 · "
                  "**{links}** 个声明链接 · **{examples}** 个调用示例 · **{mcp}** 个 Lean MCP 服务")
        note = "一个仓库可以包含多个 Lean 项目。[目录](catalog.json)按项目根目录计数，同一项目跨学科收录时只计一次。"
        nav = (f"[English](README.md) · [Lean MCP 工具](#lean-mcp-工具) · [按团队查找](docs/teams.md) · [使用说明](docs/usage.md) · "
               f"[更新日志](CHANGELOG.md)（[RSS 订阅]({FEED})） · [提交你的仓库](CONTRIBUTING.md)")
        subjects_heading, teams_heading = "数学领域", "团队"
    else:
        intro = ("**Browse Lean 4 libraries, benchmarks and formal proofs by [subject](#subjects).** "
                 "Each entry links to a source snapshot and its Lean version. "
                 "[Search by keyword or version](docs/usage.md#catalog) or "
                 "[see how proofs use lemmas](docs/examples.md).")
        counts = ("**{projects}** projects · **{repos}** repositories · **{areas}** research areas · "
                  "**{links}** declaration links · **{examples}** usage examples · **{mcp}** Lean MCP servers")
        note = ("A repository can contain several Lean projects. The [catalog](catalog.json) counts each "
                "project directory once, even when it appears under several subjects.")
        nav = (f"[简体中文](README_zh.md) · [Lean MCP servers](#lean-mcp-servers) · [By team](docs/teams.md) · [Usage guide](docs/usage.md) · "
               f"[Changelog](CHANGELOG.md) ([RSS feed]({FEED})) · [Add your project](CONTRIBUTING.md)")
        subjects_heading, teams_heading = "Subjects", "Teams"
    return markdown([
        README_HEADER, "# Awesome Lean 4", "",
        "[![MIT License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) "
        "[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)",
        "", intro, "", counts.format(**stats), "", note, "", nav, "",
        *highlight_lines(lang, *highlights), "",
        f"## {subjects_heading}", "", *topic_table(lang), "",
        *mcp_overview(lang, mcp_rows), "", f"## {teams_heading}", "", teams,
    ])


def pages(rows):
    buckets = {slug: [] for slug in AREAS}
    for row in rows:
        for slug in row["areas"]:
            buckets[slug].append(row)
    empty = [slug for slug, group in buckets.items() if not group]
    if empty:
        raise ValueError(f"Empty directions: {empty}")
    for key in TOPICS:
        yield f"docs/{key}.md", subject_page(key, buckets)
    yield "docs/teams.md", team_page(rows)
    yield "docs/examples.md", examples_page(rows)
    mcp_rows = list(servers())
    stats = catalog_stats(rows, mcp_rows)
    highlights = load_highlights(rows)
    yield "docs/mcp.md", mcp_directory(mcp_rows)
    yield "README.md", homepage("title", stats, mcp_rows, highlights)
    yield "README_zh.md", homepage("zh", stats, mcp_rows, highlights)
    yield "catalog.json", json.dumps(rows, ensure_ascii=False, indent=2) + "\n"
    yield "feed.xml", atom()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="*", help="keywords or Lean declaration names")
    parser.add_argument("--lean", help="exact Lean version, e.g. 4.29.1")
    parser.add_argument("--owner", help="GitHub owner or team name")
    parser.add_argument("--topic", choices=TOPICS, help="subject, including cross-listed projects")
    parser.add_argument("--area", help="research area ID or exact English or Chinese label")
    parser.add_argument("--kind", choices=["projects", "links", "examples", "mcp"])
    parser.add_argument("--limit", type=int)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--list-topics", action="store_true", help="list subjects and area IDs")
    mode.add_argument("--readme", action="store_true", help="write all generated pages and JSON")
    mode.add_argument("--check", action="store_true", help="check generated files without writing")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    if args.readme or args.check or args.list_topics:
        if args.terms or args.lean or args.owner or args.kind or args.topic or args.area or args.limit is not None:
            parser.error("choose a search or a catalog command")
    if args.list_topics:
        print(json.dumps(TOPICS, ensure_ascii=False, indent=2))
        return
    if args.readme or args.check:
        rows = list(projects())
        stale = []
        for name, content in pages(rows):
            path = ROOT / name
            if args.check:
                if not path.exists() or path.read_text(encoding="utf-8") != content:
                    stale.append(name)
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content.encode("utf-8"))
        if stale:
            parser.error("regenerate with --readme: " + ", ".join(stale))
        return
    words = " ".join(args.terms).split()
    if any(not normalize(w) for w in words) or (args.owner is not None and not normalize(args.owner)):
        parser.error("queries must contain letters or numbers")
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be positive")
    if args.kind == "mcp" or (not args.kind and words and words[0].lower() == "mcp"):
        if args.lean or args.topic or args.area:
            parser.error("MCP servers use keywords and --owner, not Lean project filters")
        if words and words[0].lower() == "mcp":
            words = words[1:]
        hits = search_servers(words, args.owner)
        print(json.dumps(list(hits)[:args.limit], ensure_ascii=False, indent=2))
        return
    area = None
    if args.area is not None:
        area = next((slug for slug, a in AREAS.items()
                     if normalize(args.area) in {normalize(slug), normalize(a["title"]), normalize(a["zh"])}), None)
        if not area:
            parser.error("unknown --area, see --list-topics")
        if args.topic and args.topic != AREAS[area]["topic"]:
            parser.error("--area does not belong to --topic")
    hits = search(projects(), words, lean=args.lean, owner=args.owner, topic=args.topic,
                  area=area, kind=args.kind or "auto")
    print(json.dumps(list(hits)[:args.limit], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
