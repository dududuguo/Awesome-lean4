"""Look for intermediate results in a pinned source snapshot via lean-local-search-mcp."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import quote
from urllib.request import urlopen

from awesome import normalize, projects


def path_in_root(path, prefix):
    return (path.endswith(".lean") and path.startswith(prefix) and "\\" not in path
            and ":" not in path and not {"", ".", "..", ".git", ".lake"}.intersection(path.split("/"))
            and not any(Path(part).is_reserved() for part in path.split("/")))


def export_sources(p, args, destination):
    """Read only plain Lean source files. Never check out a tree or start Lake."""
    root = p["root"] + "/" if p["root"] else ""
    prefix = root + (args.path.strip("/") + "/" if args.path else "")
    if args.linked:
        base = p["repo"] + "/blob/" + p["rev"] + "/"
        files = {l["url"].removeprefix(base).split("#")[0] for l in p["links"]}
        for path in sorted(files):
            if path_in_root(path, prefix):
                url = p["repo"].replace("github.com/", "raw.githubusercontent.com/")
                with urlopen(f"{url}/{p['rev']}/{quote(path)}", timeout=30) as response:
                    write_source(destination, path[len(root):], response.read())
        return

    git = ["git", "-C", str(args.checkout)]
    listing = subprocess.check_output(git + ["ls-tree", "-rz", p["rev"]])
    blobs = {}
    for line in listing.split(b"\0"):
        if not line:
            continue
        meta, path = line.decode("utf-8", errors="surrogateescape").split("\t", 1)
        mode, kind, digest = meta.split()
        if mode in ("100644", "100755") and kind == "blob" and path_in_root(path, prefix):
            blobs[path[len(root):]] = digest
    if not blobs:
        return
    with subprocess.Popen(git + ["cat-file", "--batch"], stdin=subprocess.PIPE,
                          stdout=subprocess.PIPE) as proc:
        for path, digest in blobs.items():
            proc.stdin.write((digest + "\n").encode("ascii"))
            proc.stdin.flush()
            oid, kind, length = proc.stdout.readline().split()
            if oid.decode() != digest or kind != b"blob":
                raise ValueError(f"Unexpected Git object for {path}")
            content = proc.stdout.read(int(length))
            if len(content) != int(length) or proc.stdout.read(1) != b"\n":
                raise ValueError(f"Incomplete Git object for {path}")
            write_source(destination, path, content)
        proc.stdin.close()


def write_source(destination, path, content):
    target = destination / path
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("xb") as out:
        out.write(content)


def request(proc, method, params, number=None):
    packet = {"jsonrpc": "2.0", "method": method, "params": params}
    if number is not None:
        packet["id"] = number
    proc.stdin.write(json.dumps(packet) + "\n")
    proc.stdin.flush()
    if number is None:
        return
    response = json.loads(proc.stdout.readline())
    if response.get("id") != number or "error" in response:
        raise ValueError(response.get("error", "Unexpected MCP reply"))
    return response["result"]


def match_card(card, given, goal):
    if card["kind"] not in ("theorem", "lemma") or re.search(r"\bprivate\b", card["statement"]):
        return False
    premises = " ".join(normalize(s) for s in card.get("premises", []))
    conclusion = normalize(card.get("conclusion") or "")
    return (all(normalize(word) in premises for word in given)
            and all(normalize(word) in conclusion for word in goal.split()))


def query(proc, p, args):
    request(proc, "initialize", {"protocolVersion": "2024-11-05", "capabilities": {},
            "clientInfo": {"name": "awesome-lean4", "version": "1"}}, 1)
    request(proc, "notifications/initialized", {})

    def call(name, **arguments):
        raw = request(proc, "tools/call", {"name": name, "arguments": arguments}, 2)
        if raw.get("isError"):
            raise ValueError(raw["content"][0]["text"])
        return json.loads(raw["content"][0]["text"])

    def location(c):
        prefix = p["root"] + "/" if p["root"] else ""
        path = quote(prefix + c["file_path"].replace("\\", "/"))
        return {"decl": c["qualified_name"],
                "url": f"{p['repo']}/blob/{p['rev']}/{path}#L{c['start_line']}"}

    index = call("index_repository", mode="full", background=False)
    hits = []
    offset = 0
    while len(hits) < args.limit:
        page = call("search_theorems", premise=" ".join(args.given), conclusion=args.goal,
                    cards=True, limit=50, offset=offset)
        for card in page["results"]:
            if not match_card(card, args.given, args.goal):
                continue
            hit = {**location(card), "import": card.get("import"), "signature": card["statement"],
                   "premises": card["premises"], "conclusion": card["conclusion"]}
            if args.uses:
                trace = call("trace_path", qualified_name=hit["decl"], direction="inbound", depth=1)
                hit["possible_uses_by_identifier"] = [location(c) for c in trace.get("inbound", [])[:8]]
            hits.append(hit)
            if len(hits) >= args.limit:
                break
        offset += len(page["results"])
        if not page["results"] or offset >= page["total"]:
            break
    return {"repo": p["repo"], "rev": p["rev"], "root": p["root"], "lean": p["lean"],
            "scope": "linked files only" if args.linked else "pinned Git sources",
            "path": args.path, "indexed_files": index["indexed_files"],
            "method": "source text candidates, no elaboration", "results": hits}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", help="GitHub owner/repo from the catalog")
    parser.add_argument("--root", help="project root for a multi-project repository")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--checkout", type=Path, help="local Git repository containing the indexed commit")
    source.add_argument("--linked", action="store_true", help="download only files linked by this entry")
    parser.add_argument("--path", default="", help="restrict to a package-relative folder")
    parser.add_argument("--mcp-dir", type=Path, default=os.environ.get("LEAN_LOCAL_SEARCH_MCP"),
                        help="trusted lean-local-search-mcp installation directory")
    parser.add_argument("--given", action="append", default=[], help="premise symbol, repeatable")
    parser.add_argument("--goal", required=True, help="conclusion symbol or keywords")
    parser.add_argument("--uses", action="store_true", help="include possible uses within scanned files")
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()
    if args.limit < 1 or not normalize(args.goal) or any(not normalize(w) for w in args.given):
        parser.error("use a positive limit and nonempty search symbols")
    rows = [p for p in projects() if p["repo"].lower() == "https://github.com/" + args.repo.lower()
            and (args.root is None or args.root == p["root"])]
    if len(rows) != 1:
        parser.error("specify one catalog repository and, if needed, --root: " + str([p["root"] for p in rows]))
    if not args.mcp_dir:
        parser.error("set LEAN_LOCAL_SEARCH_MCP or use --mcp-dir (see docs/usage.md#lemmas)")
    install = args.mcp_dir.resolve()
    server = install / "tools/lean_local_search_mcp.py"
    python = install / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not server.is_file():
        parser.error("lean-local-search-mcp server not found in --mcp-dir")
    with TemporaryDirectory(prefix="awesome-lemmas-") as tmp:
        source_dir = Path(tmp) / "source"
        try:
            export_sources(rows[0], args, source_dir)
        except subprocess.CalledProcessError:
            parser.error("the local Git repository must contain the catalog revision " + rows[0]["rev"])
        except OSError as error:
            parser.error(f"could not read the source snapshot: {error}")
        if not source_dir.exists():
            parser.error("no files in this scope, try --checkout or a broader --path")
        env = dict(os.environ, LEAN_SEARCH_INDEX_ROOT=str(Path(tmp) / "index"), PYTHONUTF8="1")
        cmd = [str(python) if python.is_file() else sys.executable, str(server), "--repo", str(source_dir)]
        with subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              cwd=install, env=env, encoding="utf-8") as proc:
            result = query(proc, rows[0], args)
        if not result["indexed_files"]:
            parser.error("no source was indexed, check the MCP configuration")
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
