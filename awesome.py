"""Offline search and Markdown generation for Awesome Lean 4 (Python 3.9+)."""

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TOPICS = json.loads((ROOT / "topics.json").read_text(encoding="utf-8"))
AREAS = {}
for subject, info in TOPICS.items():
    for slug, details in info["areas"].items():
        if slug in AREAS or not re.fullmatch(r"[a-z0-9-]+", slug):
            raise ValueError(f"Invalid or duplicate area {slug}")
        AREAS[slug] = {**details, "topic": subject}

TEAMS = {
    "anthropics": "Anthropic",
    "openai": "OpenAI",
    "plasma-ai": "Plasma AI",
    "google-deepmind": "Google DeepMind",
    "axiommath": "Axiom Math",
    "math-inc": "Math Inc",
    "project-numina": "Project Numina",
}
HEADER = "<!-- Generated from topics.json and data/*.json with python awesome.py --readme -->"
SOURCE = re.compile(r"([\w./+-]+\.lean)#L([1-9]\d*)")


def clean_path(path):
    return not path or (re.fullmatch(r"[\w./+-]+", path)
                        and not {"", ".", ".."}.intersection(path.split("/")))


def source_url(base, prefix, path):
    match = SOURCE.fullmatch(path)
    if not match or not clean_path(match[1]) or not path.startswith(prefix):
        raise ValueError(f"Invalid source in {base}{prefix}: {path}")
    return base + path


def projects():
    """One record per repository and package root, independent of the branch tip."""
    seen = set()
    unknown = {p.stem for p in (ROOT / "data").glob("*.json")} - TOPICS.keys()
    if unknown:
        raise ValueError(f"Unknown topic files: {sorted(unknown)}")
    for topic, info in TOPICS.items():
        rows = json.loads((ROOT / "data" / f"{topic}.json").read_text(encoding="utf-8"))
        for p in rows:
            slug, rev, lean = p["repo"], p["rev"], p["lean"]
            root = p.get("root", "")
            entry = p.get("entry", root)
            key = (slug.casefold(), root)
            if key in seen:
                raise ValueError(f"Duplicate project {key}")
            seen.add(key)
            areas = p["areas"]
            if (not areas or areas[0] not in info["areas"] or len(set(areas)) != len(areas)
                    or not set(areas).issubset(AREAS)):
                raise ValueError(f"Check primary and cross-listed areas for {key}: {areas}")
            if not (re.fullmatch(r"[\w.-]+/[\w.-]+", slug, re.ASCII)
                    and p.get("kind", "project") in {"project", "mirror", "benchmark", "statements"}
                    and not (p.get("kind") == "statements" and p.get("links"))
                    and clean_path(slug) and clean_path(root) and clean_path(entry)
                    and (not root or entry == root or entry.startswith(root + "/"))
                    and re.fullmatch(r"[a-f0-9]{40}", rev)
                    and re.fullmatch(r"4\.\d+\.\d+(?:-rc\d+)?", lean)):
                raise ValueError(f"Invalid repository, path, pin or version for {key}")
            owner, name = slug.split("/")
            repo = "https://github.com/" + slug
            base = f"{repo}/blob/{rev}/"
            prefix = root + "/" if root else ""
            links = []
            for link in p.get("links", []):
                if any(item["decl"] == link["decl"] for item in links):
                    raise ValueError(f"Duplicate declaration for {key}: {link['decl']}")
                scope = link.get("areas", areas)
                if not scope or not set(scope).issubset(areas):
                    raise ValueError(f"Invalid areas for {key}: {link['decl']}")
                item = {"title": link["title"], "decl": link["decl"], "areas": scope,
                        "keywords": link.get("keywords", ""),
                        "url": source_url(base, prefix, link["source"])}
                if "example" in link:
                    ex = link["example"]
                    if ex["area"] not in scope or ex["source"] == link["source"]:
                        raise ValueError(f"Invalid use example for {key}: {link['decl']}")
                    item["example"] = {"title": ex["title"], "zh": ex["zh"], "area": ex["area"],
                                       "url": source_url(base, prefix, ex["source"])}
                links.append(item)
            yield {
                "project": p.get("name", name), "title": p["title"], "topic": info["title"], "areas": areas,
                "category": topic, "owner": owner, "repo": repo, "root": root, "rev": rev,
                "kind": p.get("kind", "project"), "lean": lean,
                "url": f"{repo}/tree/{rev}" + ("/" + entry if entry else ""),
                "toolchain": base + prefix + "lean-toolchain",
                "keywords": p.get("keywords", ""), "links": links,
            }


def normalize(text):
    text = unicodedata.normalize("NFKD", text.casefold())
    return "".join(c for c in text if c.isalnum())


def direction_names(slug):
    area = AREAS[slug]
    subject = TOPICS[area["topic"]]
    return [area["title"], area["zh"], area.get("aliases", ""), subject["title"], subject["zh"]]


def search(rows, terms, *, lean=None, owner=None, topic=None, area=None, kind="auto"):
    """Prefer exact names, then text hits, then matches via a subject or area."""
    terms = [normalize(t) for t in terms]
    query = "".join(terms)

    def rank(fields, scope):
        if not terms:
            return 0
        if query in (normalize(field) for field in fields[:2]):
            return 0
        tokens = [normalize(word) for field in fields for word in field.split()]
        missing = [t for t in terms if not any(
            word == t if t.isdecimal() else t in word for word in tokens)]
        if not missing:
            return 1
        for slug in scope:
            names = [normalize(s) for s in direction_names(slug)]
            if all(any(t in name for name in names) for t in missing):
                return 2
        return None

    results = []
    for p in rows:
        team = TEAMS.get(p["owner"].casefold(), "")
        if owner and normalize(owner) not in {normalize(p["owner"]), normalize(team)}:
            continue
        if lean and p["lean"] != lean.removeprefix("v"):
            continue
        scope = [a for a in p["areas"] if (not topic or AREAS[a]["topic"] == topic)
                 and (not area or a == area)]
        if not scope:
            continue
        shared = [p["project"], p["owner"], team, p["root"], p["repo"].split("/")[-1],
                  p["repo"].removeprefix("https://github.com/")]
        fields = [p["project"], p["title"], p["keywords"], *shared[1:]]
        base = {k: p[k] for k in ("project", "repo", "root", "lean", "category")}
        hits = []
        for link in p["links"]:
            relevant = [s for s in scope if s in link["areas"]]
            ex = link.get("example")
            if not relevant or (kind == "examples" and not ex):
                continue
            # A narrow link cannot inherit another area's words from the project description.
            context = fields if link["areas"] == p["areas"] else shared
            tasks = [ex["title"], ex["zh"]] if ex else []
            score = rank([link["decl"], link["title"], link["keywords"], *tasks, *context], relevant)
            if score is not None:
                hits.append((score, {**base, "kind": "declaration", "source_kind": p["kind"],
                                     **{k: link[k] for k in ("title", "decl", "url", "areas", "example")
                                        if k in link}}))
        if hits and kind != "projects":
            results.extend(hits)
        elif kind not in ("links", "examples"):
            score = rank(fields, scope)
            if hits or score is not None:
                best = min([s for s, _ in hits] + ([score] if score is not None else []))
                results.append((best, {**base, "kind": p["kind"], "title": p["title"],
                                       "url": p["url"], "areas": p["areas"]}))
    for _, result in sorted(results, key=lambda pair: pair[0]):
        yield result


def repo_count(rows):
    return len({p["repo"].casefold() for p in rows})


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
             "[All subjects](../README.md) · [中文目录](../readme_zh.md) · [By team](teams.md) · [使用说明 / Guide](usage.md)", "",
             f"[Submit a project / 提交项目](../CONTRIBUTING.md) · [data/{key}.json](../data/{key}.json)", ""]
    for slug, area in info["areas"].items():
        lines.append(f"- [{area['title']} · {area['zh']}](#{slug}) ({len(buckets[slug])})")
    for slug, area in info["areas"].items():
        lines.extend(["", f'<a name="{slug}"></a>', "", f"## {area['title']} · {area['zh']}", "",
                      *entry_lines(buckets[slug], slug), "", "[↑ Top](#overview)"])
    return markdown(lines)


def team_page(rows):
    lines = [HEADER, "# Projects by team · 按团队查找", "",
             "[All subjects](../README.md) · [中文目录](../readme_zh.md) · [使用说明 / Guide](usage.md)", "",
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
             "[All subjects](../README.md) · [中文目录](../readme_zh.md) · [搜索更多引理](usage.md#lemmas)", "",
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
        yield f"| **[{info[lang]}]({page})** | {links} |"


def homepage(rows, lang):
    teams = " · ".join(f"[{name}](docs/teams.md#{team_anchor(name)})" for name in TEAMS.values())
    count = sum(len(p["links"]) for p in rows)
    if lang == "zh":
        intro = "按研究方向查找 Lean 4 数学项目、定理和可复用的引理。"
        nav = ("[English](README.md) · [按用途找引理](docs/examples.md) · [使用说明](docs/usage.md) · "
               "[按团队查找](docs/teams.md) · [更新日志](CHANGELOG.md) · [提交你的仓库](CONTRIBUTING.md)")
        stats = (f"{repo_count(rows)} 个仓库 · {len(TOPICS)} 个领域 · "
                 f"{len(AREAS)} 个研究方向 · {count} 个声明链接")
        subjects_heading, teams_heading = "数学领域", "团队"
    else:
        intro = "A curated index of Lean 4 mathematics, from research projects to reusable lemmas."
        nav = ("[简体中文](readme_zh.md) · [Reuse examples](docs/examples.md) · [Usage guide](docs/usage.md) · "
               "[By team](docs/teams.md) · [Changelog](CHANGELOG.md) · [Add your project](CONTRIBUTING.md)")
        stats = (f"{repo_count(rows)} repositories · {len(TOPICS)} subjects · "
                 f"{len(AREAS)} areas · {count} declaration links")
        subjects_heading, teams_heading = "Subjects", "Teams"
    return markdown([
        HEADER, "# Awesome Lean 4", "",
        "[![MIT License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) "
        "[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)",
        "", nav, "", intro, "", f"**{stats}**", "",
        f"## {subjects_heading}", "", *topic_table(lang), "", f"## {teams_heading}", "", teams,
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
    yield "README.md", homepage(rows, "title")
    yield "readme_zh.md", homepage(rows, "zh")
    yield "catalog.json", json.dumps(rows, ensure_ascii=False, indent=2) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="*", help="keywords or Lean declaration names")
    parser.add_argument("--lean", help="exact Lean version, e.g. 4.29.1")
    parser.add_argument("--owner", help="GitHub owner or team name")
    parser.add_argument("--topic", choices=TOPICS, help="subject, including cross-listed projects")
    parser.add_argument("--area", help="research area ID or exact English or Chinese label")
    parser.add_argument("--kind", choices=["projects", "links", "examples"])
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
    rows = list(projects())
    if args.readme or args.check:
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
    area = None
    if args.area is not None:
        area = next((slug for slug, a in AREAS.items()
                     if normalize(args.area) in {normalize(slug), normalize(a["title"]), normalize(a["zh"])}), None)
        if not area:
            parser.error("unknown --area, see --list-topics")
        if args.topic and args.topic != AREAS[area]["topic"]:
            parser.error("--area does not belong to --topic")
    hits = search(rows, words, lean=args.lean, owner=args.owner, topic=args.topic,
                  area=area, kind=args.kind or "auto")
    print(json.dumps(list(hits)[:args.limit], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
