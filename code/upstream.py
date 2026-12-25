"""Refresh a team's Lean snapshots and add its new Lean 4 repositories (Python 3.9+).

    python code/upstream.py --owner openai --summary summary.md
    python code/upstream.py --owner OurGoldbachProofs --owner Goldbach-Proofs

A snapshot moves to the branch tip only when every declaration and usage line can be found
again at the new commit. New repositories go to collections/papers for a reviewer to file.
The script changes nothing when the upstream repositories have not changed.
"""

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

from catalog import ROOT, TEAMS, TOPICS

API = "https://api.github.com"
RAW = "https://raw.githubusercontent.com"
NEW_TOPIC, NEW_AREA = "collections", "papers"
ROOTS = ("", "lean")
TOOLCHAIN = re.compile(r"leanprover/lean4:v?(4\.\d+\.\d+(?:-rc\d+)?)")
DECLARATION = r"(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)"


class GitHub:
    """Repository metadata from the REST API, files from immutable raw snapshots."""

    def __init__(self, token=None):
        self.token = token
        self.cache = {}

    def get(self, url, accept="application/vnd.github+json", auth=True):
        if url not in self.cache:
            request = urllib.request.Request(url, headers={"Accept": accept, "User-Agent": "awesome-lean4"})
            if auth and self.token:
                request.add_header("Authorization", f"Bearer {self.token}")
            try:
                with urllib.request.urlopen(request, timeout=60) as response:
                    self.cache[url] = response.read().decode("utf-8")
            except urllib.error.HTTPError as error:
                if error.code != 404:
                    raise
                self.cache[url] = None
        return self.cache[url]

    def repos(self, owner):
        for kind in ("orgs", "users"):
            found, page = [], 1
            while True:
                text = self.get(f"{API}/{kind}/{owner}/repos?type=public&per_page=100&page={page}")
                if text is None:
                    break
                batch = json.loads(text)
                found.extend(batch)
                if len(batch) < 100:
                    return found
                page += 1
        raise ValueError(f"Unknown GitHub owner: {owner}")

    def head(self, slug, branch):
        ref = urllib.parse.quote(branch, safe="")
        return self.get(f"{API}/repos/{slug}/commits/{ref}", "application/vnd.github.sha").strip()

    def file(self, slug, rev, path):
        return self.get(f"{RAW}/{slug}/{rev}/{urllib.parse.quote(path)}", "text/plain", auth=False)


def dump(value, depth=0):
    """Match the hand-written data files: two-space indent, scalar lists on one line."""
    pad = "  " * depth
    if isinstance(value, dict):
        if not value:
            return "{}"
        items = (f"{pad}  {json.dumps(k, ensure_ascii=False)}: {dump(v, depth + 1)}" for k, v in value.items())
        return "{\n" + ",\n".join(items) + f"\n{pad}}}"
    if isinstance(value, list):
        if all(not isinstance(v, (dict, list)) for v in value):
            return "[" + ", ".join(json.dumps(v, ensure_ascii=False) for v in value) + "]"
        return "[\n" + ",\n".join(f"{pad}  {dump(v, depth + 1)}" for v in value) + f"\n{pad}]"
    return json.dumps(value, ensure_ascii=False)


def lean_version(text):
    match = TOOLCHAIN.fullmatch(text.strip()) if text else None
    return match[1] if match else None


class Stale(Exception):
    pass


def relocate(gh, slug, old, new, source, decl=None):
    """Return the source at the new commit, or raise Stale when the line is ambiguous or gone."""
    path, _, anchor = source.partition("#L")
    line = int(anchor)
    before, after = gh.file(slug, old, path), gh.file(slug, new, path)
    if after is None:
        raise Stale(f"`{path}` was removed")
    old_lines, new_lines = (before or "").splitlines(), after.splitlines()
    wanted = old_lines[line - 1].strip() if 0 < line <= len(old_lines) else None
    if wanted and line <= len(new_lines) and new_lines[line - 1].strip() == wanted:
        return source
    if wanted:
        same = [i for i, text in enumerate(new_lines, 1) if text.strip() == wanted]
        if len(same) == 1:
            return f"{path}#L{same[0]}"
    if decl:
        name = re.escape(decl.rsplit(".", 1)[-1])
        pattern = re.compile(rf"\b{DECLARATION}\s+(?:[\w.]+\.)?{name}(?![\w.'!?])")
        hits = [i for i, text in enumerate(new_lines, 1) if pattern.search(text)]
        if len(hits) == 1:
            return f"{path}#L{hits[0]}"
    raise Stale(f"cannot find `{decl or wanted}` in `{path}`")


def refresh(gh, record, head):
    """Copy of the record pinned to head, plus the sources that moved."""
    slug, old, root = record["repo"], record["rev"], record.get("root", "")
    lean = lean_version(gh.file(slug, head, f"{root}/lean-toolchain" if root else "lean-toolchain"))
    if not lean:
        raise Stale("no Lean 4 toolchain at the new commit")
    links, moved = [], []
    for link in record.get("links", []):
        link = dict(link)
        source = relocate(gh, slug, old, head, link["source"], link["decl"])
        if source != link["source"]:
            moved.append(f"`{link['decl']}` {link['source']} → {source}")
            link["source"] = source
        if "example" in link:
            ex = dict(link["example"])
            source = relocate(gh, slug, old, head, ex["source"])
            if source != ex["source"]:
                moved.append(f"use of `{link['decl']}` {ex['source']} → {source}")
                ex["source"] = source
            link["example"] = ex
        links.append(link)
    updated = dict(record, rev=head, lean=lean)
    if links:
        updated["links"] = links
    return updated, moved


def looks_like_lean(repo):
    """Skip the toolchain lookup for repositories with no sign of Lean."""
    words = " ".join([repo["name"], repo.get("description") or "", *repo.get("topics", [])])
    return repo.get("language") == "Lean" or re.search(r"(?i)\blean", words)


def discover(gh, repo):
    """A collections/papers record for a public Lean 4 repository, or None."""
    slug, branch = repo["full_name"], repo["default_branch"]
    if not looks_like_lean(repo):
        return None
    for root in ROOTS:
        text = gh.file(slug, branch, f"{root}/lean-toolchain" if root else "lean-toolchain")
        lean = lean_version(text)
        if lean:
            head = gh.head(slug, branch)
            lean = lean_version(gh.file(slug, head, f"{root}/lean-toolchain" if root else "lean-toolchain"))
            if not lean:
                return None
            title = (repo.get("description") or repo["name"]).strip().rstrip(".")
            record = {"areas": [NEW_AREA], "repo": slug, "title": title, "rev": head, "lean": lean}
            if root:
                record["root"] = root
            record["keywords"] = TEAMS.get(repo["owner"]["login"].casefold(), repo["owner"]["login"])
            return record
    return None


def sync(gh, owner, data):
    """Update data (topic -> records) in place and return Markdown notes for the pull request."""
    repos = {r["full_name"].casefold(): r for r in gh.repos(owner)}
    known = {p["repo"].casefold() for rows in data.values() for p in rows}
    updated, added, skipped = [], [], []
    heads = {}
    for topic, rows in data.items():
        for i, record in enumerate(rows):
            slug = record["repo"]
            repo = repos.get(slug.casefold())
            if slug.split("/")[0].casefold() != owner.casefold() or not repo or repo.get("archived"):
                continue
            if slug not in heads:
                heads[slug] = gh.head(repo["full_name"], repo["default_branch"])
            head = heads[slug]
            if head == record["rev"]:
                continue
            label = slug + (f"/{record['root']}" if record.get("root") else "")
            try:
                rows[i], moved = refresh(gh, record, head)
            except Stale as reason:
                skipped.append(f"- `{label}`: {reason}, kept `{record['rev'][:12]}`")
                continue
            compare = f"https://github.com/{slug}/compare/{record['rev'][:12]}...{head[:12]}"
            version = record["lean"] if record["lean"] == rows[i]["lean"] else f"{record['lean']} → {rows[i]['lean']}"
            updated.append(f"- [`{label}`]({compare}) · Lean {version}")
            updated.extend(f"  - {line}" for line in moved)
    for key, repo in sorted(repos.items()):
        if key in known or repo.get("fork") or repo.get("archived") or repo.get("private"):
            continue
        record = discover(gh, repo)
        if record:
            data[NEW_TOPIC].append(record)
            added.append(f"- [`{record['repo']}`](https://github.com/{record['repo']}/tree/{record['rev']})"
                         f" · {record['title']} · Lean {record['lean']}")
    notes = []
    if added:
        notes += ["**New repositories / 新仓库** (filed under Research papers; check the title and areas)", "", *added, ""]
    if updated:
        notes += ["**Updated snapshots / 更新快照** (open each link to see the new upstream commits)", "", *updated, ""]
    if skipped:
        notes += ["**Kept / 未更新**", "", *skipped, ""]
    return notes


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--owner", action="append", help="GitHub organization or user (repeatable, default openai)")
    parser.add_argument("--summary", help="write Markdown notes for the pull request here")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    paths = {topic: ROOT / "data" / f"{topic}.json" for topic in TOPICS}
    data = {topic: json.loads(path.read_text(encoding="utf-8")) for topic, path in paths.items()}
    original = {topic: dump(rows) for topic, rows in data.items()}
    owners = args.owner or ["openai"]
    gh = GitHub(os.environ.get("GITHUB_TOKEN"))
    notes = []
    for owner in owners:
        found = sync(gh, owner, data)
        if found:
            notes += [f"### {owner}", "", *found] if len(owners) > 1 else found
    for topic, rows in data.items():
        if dump(rows) != original[topic]:
            paths[topic].write_bytes((dump(rows) + "\n").encode("utf-8"))
    text = "\n".join(notes) if notes else f"No changes from {', '.join(owners)}."
    print(text)
    if args.summary:
        with open(args.summary, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")


if __name__ == "__main__":
    main()
