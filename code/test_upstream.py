import json
import unittest

from catalog import ROOT, TOPICS
from upstream import Stale, dump, refresh, sync

OLD, NEW = "a" * 40, "b" * 40


class FakeGitHub:
    def __init__(self, repos, heads, files):
        self._repos, self.heads, self.files = repos, heads, files

    def repos(self, owner):
        return [r for r in self._repos if r["owner"]["login"] == owner]

    def head(self, slug, branch):
        return self.heads[slug]

    def file(self, slug, rev, path):
        return self.files.get((slug, rev, path))


def repo(name, **extra):
    return {"full_name": f"team/{name}", "name": name, "owner": {"login": "team"},
            "default_branch": "main", "language": "Lean", **extra}


def record(**extra):
    return {"areas": ["papers"], "repo": "team/proofs", "title": "Proofs", "rev": OLD, "lean": "4.30.0",
            "links": [{"title": "Main", "decl": "Proofs.main", "source": "Main.lean#L2",
                       "example": {"title": "Use", "zh": "用法", "area": "papers", "source": "Use.lean#L1"}}],
            **extra}


class UpstreamTest(unittest.TestCase):
    def test_data_files_round_trip(self):
        for topic in TOPICS:
            text = (ROOT / "data" / f"{topic}.json").read_text(encoding="utf-8")
            self.assertEqual(dump(json.loads(text)) + "\n", text, topic)

    def test_moved_lines_follow_the_declaration(self):
        files = {
            ("team/proofs", NEW, "lean-toolchain"): "leanprover/lean4:v4.31.0-rc1\n",
            ("team/proofs", OLD, "Main.lean"): "import X\ntheorem main : True := trivial\n",
            ("team/proofs", NEW, "Main.lean"): "import X\n\n/-- doc -/\npublic theorem Proofs.main : True := trivial\n",
            ("team/proofs", OLD, "Use.lean"): "example := Proofs.main\n",
            ("team/proofs", NEW, "Use.lean"): "-- new\nexample := Proofs.main\n",
        }
        gh = FakeGitHub([], {}, files)
        updated, moved = refresh(gh, record(), NEW)
        self.assertEqual((updated["rev"], updated["lean"]), (NEW, "4.31.0-rc1"))
        link = updated["links"][0]
        self.assertEqual((link["source"], link["example"]["source"]), ("Main.lean#L4", "Use.lean#L2"))
        self.assertEqual(len(moved), 2)
        self.assertEqual(record()["links"][0]["source"], "Main.lean#L2")

    def test_ambiguous_or_missing_declarations_keep_the_snapshot(self):
        base = {("team/proofs", NEW, "lean-toolchain"): "leanprover/lean4:v4.31.0\n",
                ("team/proofs", OLD, "Main.lean"): "import X\ntheorem main : True := trivial\n"}
        for text in ("theorem main : 1 = 1 := rfl\ntheorem A.main : True := trivial\n", "theorem other : True := trivial\n"):
            gh = FakeGitHub([], {}, {**base, ("team/proofs", NEW, "Main.lean"): text})
            with self.assertRaises(Stale):
                refresh(gh, record(), NEW)
        gh = FakeGitHub([], {}, {("team/proofs", NEW, "lean-toolchain"): "leanprover-community/lean:3.51.1\n"})
        with self.assertRaises(Stale):
            refresh(gh, record(links=[]), NEW)

    def test_sync_adds_new_lean4_repositories_once(self):
        repos = [repo("proofs"), repo("fresh", description="Fresh certificates."), repo("sdk", language="Python"),
                 repo("old", archived=True), repo("lean3")]
        files = {("team/fresh", "main", "lean-toolchain"): None,
                 ("team/fresh", "main", "lean/lean-toolchain"): "leanprover/lean4:v4.36.0\n",
                 ("team/fresh", NEW, "lean/lean-toolchain"): "leanprover/lean4:v4.36.0\n",
                 ("team/lean3", "main", "lean-toolchain"): "leanprover-community/lean:3.51.1\n"}
        gh = FakeGitHub(repos, {"team/proofs": OLD, "team/fresh": NEW}, files)
        data = {"collections": [record(links=[])], "algebra": []}
        notes = sync(gh, "team", data)
        self.assertEqual(data["collections"][0]["rev"], OLD)
        fresh = data["collections"][1]
        self.assertEqual((fresh["repo"], fresh["root"], fresh["rev"], fresh["lean"], fresh["title"], fresh["areas"]),
                         ("team/fresh", "lean", NEW, "4.36.0", "Fresh certificates", ["papers"]))
        self.assertEqual(len(data["collections"]), 2)
        self.assertTrue(any("team/fresh" in line for line in notes))
        self.assertEqual(sync(gh, "team", data), [])

    def test_each_owner_only_touches_its_own_records(self):
        other = {"full_name": "lab/notes", "name": "notes", "owner": {"login": "lab"},
                 "default_branch": "main", "language": "Lean"}
        files = {("lab/notes", "main", "lean-toolchain"): "leanprover/lean4:v4.36.0\n",
                 ("lab/notes", NEW, "lean-toolchain"): "leanprover/lean4:v4.36.0\n"}
        gh = FakeGitHub([repo("proofs"), other], {"team/proofs": NEW, "lab/notes": NEW}, files)
        data = {"collections": [record(links=[])]}
        notes = sync(gh, "lab", data)
        self.assertEqual(data["collections"][0]["rev"], OLD)
        self.assertEqual([p["repo"] for p in data["collections"]], ["team/proofs", "lab/notes"])
        self.assertTrue(any("lab/notes" in line for line in notes))


if __name__ == "__main__":
    unittest.main()
