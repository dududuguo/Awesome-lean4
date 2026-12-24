"""Load, validate and search the Lean 4 project catalog."""

import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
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
    "ourgoldbachproofs": "Our Proof",
    "goldbach-proofs": "Goldbach Proofs",
}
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
