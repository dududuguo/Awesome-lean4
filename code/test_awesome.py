import json
import re
import unittest
from urllib.parse import urlsplit

from awesome import pages
from catalog import AREAS, ROOT, TOPICS, projects, search
from find_lemmas import match_card, path_in_root
from mcp_index import GROUPS, search_servers, servers


class LemmaTest(unittest.TestCase):
    def test_hypotheses_and_target_are_separate(self):
        card = {"kind": "lemma", "statement": "lemma demo (h : P x) : Q x",
                "premises": ["h : P x"], "conclusion": "Q x"}
        self.assertTrue(match_card(card, ["P"], "Q"))
        self.assertFalse(match_card(card, ["Q"], "P"))
        self.assertFalse(match_card(card, ["P", "extra"], "Q"))
        self.assertFalse(match_card(dict(card, statement="private lemma demo"), ["P"], "Q"))

    def test_snapshot_scope(self):
        self.assertTrue(path_in_root("lean/OAI/Example.lean", "lean/OAI/"))
        for path in ("lean/Other.lean", "lean/OAI/../Other.lean", "lean/OAI/.lake/X.lean",
                     "lean/OAI/README.md", "lean/OAI/../../bad.lean"):
            self.assertFalse(path_in_root(path, "lean/OAI/"))


class CatalogTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = list(projects())
        cls.outputs = dict(pages(cls.rows))

    def find(self, *words, **options):
        return list(search(self.rows, words, **options))

    def test_each_root_and_declaration_is_reachable(self):
        self.assertEqual(len(self.rows), len(self.find(kind="projects")))
        links = self.find(kind="links")
        expected = {link["url"] for row in self.rows for link in row["links"]}
        self.assertEqual(len(links), len(expected))
        self.assertEqual({hit["url"] for hit in links}, expected)
        for row in self.rows:
            page = self.outputs[f"docs/{row['category']}.md"]
            for url in [row["url"], row["toolchain"], *(l["url"] for l in row["links"])]:
                self.assertIn(f"]({url})", page)

    def test_repository_with_multiple_toolchains(self):
        rows = [p for p in self.rows if p["repo"].endswith("/anthropics/formal-math")]
        self.assertEqual(len({p["repo"] for p in rows}), 1)
        self.assertGreater(len({row["root"] for row in rows}), 1)
        for row in rows:
            self.assertTrue(row["toolchain"].endswith("/" + row["root"] + "/lean-toolchain"))
            hits = self.find(row["root"], owner="Anthropic", lean="v" + row["lean"], kind="projects")
            self.assertIn(row["root"], {h["root"] for h in hits})

    def test_search_scope(self):
        self.assertTrue(self.find("次高斯", owner="dududuguo", kind="links"))
        self.assertTrue(self.find("Ruzsa", "triangle", topic="combinatorics"))
        self.assertFalse(self.find("hoeffding", "bernstein", owner="dududuguo"))
        self.assertTrue(self.find("Levent", "Alpoge", kind="projects"))
        self.assertEqual(self.find("Erdos", "173", owner="Plasma AI")[0]["decl"], "Erdos173.erdos_173")
        self.assertFalse(self.find("1730", owner="plasma-ai"))
        self.assertFalse(self.find("formal-conjectures", owner="google-deepmind", kind="links"))
        sample = dict(self.rows[0], lean="4.37.0-rc1")
        self.assertFalse(list(search([sample], [], lean="4.37.0")))

    def test_homepage_counts_match_the_catalog(self):
        repos = {row["repo"].casefold() for row in self.rows}
        areas = {slug for row in self.rows for slug in row["areas"]}
        counts = (len(self.find(kind="projects")), len(repos), len(areas), len(self.find(kind="links")),
                  len(self.find(kind="examples")), len(list(servers())))
        for name, words in (("README.md", ("projects", "repositories", "research areas",
                                           "declaration links", "usage examples", "Lean MCP servers")),
                            ("README_zh.md", ("个项目", "个仓库", "个研究方向", "个声明链接", "个调用示例", "个 Lean MCP 服务"))):
            expected = " · ".join(f"**{count}** {word}" for count, word in zip(counts, words))
            self.assertIn(expected, self.outputs[name].split("\n## ", 1)[0].splitlines())

    def test_homepage_highlights_link_to_the_same_project_roots(self):
        batch = json.loads((ROOT / "highlights.json").read_text(encoding="utf-8"))
        catalog = {(p["repo"], p["root"]): p for p in self.rows}
        for name, column in (("README.md", 0), ("README_zh.md", 1)):
            section, = [s for s in self.outputs[name].split("\n## ") if batch["date"] in s.splitlines()[0]]
            visible, research = section.split("<details>")
            table, _ = research.split("</details>")
            expected = set()
            for group in ("libraries", "benchmarks", "research"):
                for path, label in batch[group].items():
                    owner, repo, *root = path.split("/", 2)
                    p = catalog[(f"https://github.com/{owner}/{repo}", root[0] if root else "")]
                    if group == "research":
                        topic = f"](docs/{p['category']}.md)"
                        row, = [line for line in table.splitlines() if topic in line]
                        self.assertIn(f"[{label[column]}]({p['url']})", row)
                    else:
                        self.assertIn(group, p["areas"])
                        self.assertIn(f"[{label}]({p['url']})", visible)
                    expected.add(p["url"])
            self.assertIn(str(len(expected)), visible.splitlines()[0].replace(batch["date"], ""))
            self.assertCountEqual(re.findall(r"\]\((https://github.com/[^)]+)\)", section), expected)

    def test_readmes_link_to_each_other_and_the_guide(self):
        guide = (ROOT / "docs/usage.md").read_text(encoding="utf-8")
        self.assertNotIn("docs/usage.md", self.outputs)
        self.assertNotIn("CHANGELOG.md", self.outputs)
        for name, other in (("README.md", "README_zh.md"), ("README_zh.md", "README.md")):
            index = self.outputs[name]
            self.assertIn(f"]({other})", index)
            self.assertIn("](docs/usage.md)", index)
            self.assertIn("](docs/mcp.md)", index)
            self.assertIn("](CHANGELOG.md)", index)
            self.assertIn(f"](../{name})", guide)
            for command in ("python code/awesome.py", "python code/find_lemmas.py"):
                self.assertNotIn(command, re.sub(r"<!--.*?-->", "", index))
                self.assertIn(command, guide)

    def test_feed_has_one_entry_per_changelog_batch(self):
        import xml.etree.ElementTree as ET
        from feed import FEED
        ns = {"a": "http://www.w3.org/2005/Atom"}
        root = ET.fromstring(self.outputs["feed.xml"])
        dates = re.findall(r"^## (\d{4}-\d{2}-\d{2})$", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
        entries = root.findall("a:entry", ns)
        self.assertEqual([e.find("a:updated", ns).text[:10] for e in entries], dates)
        self.assertEqual(root.find("a:updated", ns).text[:10], max(dates))
        self.assertEqual(len({e.find("a:id", ns).text for e in entries}), len(entries))
        for entry in entries:
            body = entry.find("a:content", ns).text
            self.assertTrue(body.startswith("<ul><li>"))
            self.assertFalse(re.findall(r'href="(?!https://)', body))
        for name in ("README.md", "README_zh.md"):
            self.assertIn(f"]({FEED})", self.outputs[name])

    def test_mcp_directory_and_queries(self):
        entries = list(servers())
        self.assertEqual({e["group"] for e in entries}, set(GROUPS))
        page = self.outputs["docs/mcp.md"]
        for entry in entries:
            self.assertEqual(page.count(f"]({entry['setup']})"), 1)
            self.assertIn(f"/blob/{entry['rev']}/", entry["setup"])
            self.assertIn(entry, list(search_servers([entry["repo"]])))
        self.assertEqual([s["repo"] for s in search_servers(["search_shape"], "dududuguo")],
                         ["dududuguo/lean-local-search-mcp"])
        self.assertTrue(list(search_servers(["依赖分析"])))
        self.assertFalse(list(search_servers(["no-such-lean-mcp-server-here"])))

    def test_homepages_show_all_mcp_servers_by_task(self):
        entries = list(servers())
        for filename, column in (("README.md", 0), ("README_zh.md", 1)):
            page = self.outputs[filename]
            for group, label in GROUPS.items():
                task = label.split(" · ")[column]
                link = f"[{task}](docs/mcp.md#{group})"
                row, = [line for line in page.splitlines() if link in line]
                for entry in entries:
                    server = f"[{entry['repo']}]({entry['url']})"
                    self.assertEqual(server in row, entry["group"] == group)
                    self.assertEqual(page.count(server), 1)

    def test_examples_pair_declarations_with_calls(self):
        page = self.outputs["docs/examples.md"]
        examples = self.find(kind="examples")
        self.assertTrue(examples)
        expected = set()
        for row in self.rows:
            for link in row["links"]:
                if "example" not in link:
                    continue
                expected.add(link["url"])
                ex = link["example"]
                self.assertIn(ex["area"], link["areas"])
                self.assertNotEqual(ex["url"], link["url"])
                self.assertTrue(ex["url"].startswith(f"{row['repo']}/blob/{row['rev']}/"))
                for url in (link["url"], ex["url"]):
                    self.assertIn(f"]({url})", page)
        self.assertEqual(expected, {hit["url"] for hit in examples})
        self.assertTrue(all(hit["example"]["url"] for hit in examples))
        self.assertTrue(self.find("空袋", area="graph", kind="examples"))
        self.assertFalse(self.find("空袋", area="convex", kind="examples"))
        self.assertTrue(self.find("中心化", area="processes", kind="examples"))

    def test_all_areas_from_both_languages(self):
        english = self.outputs["README.md"]
        chinese = self.outputs["README_zh.md"]
        for topic in TOPICS.values():
            self.assertIn(f"| **{topic['title']}** |", english)
            self.assertIn(f"| **{topic['zh']}** |", chinese)
        for slug, area in AREAS.items():
            path = f"docs/{area['topic']}.md"
            self.assertIn(f"[{area['title']}]({path}#{slug})", english)
            self.assertIn(f"[{area['zh']}]({path}#{slug})", chinese)
            page = self.outputs[path]
            section = page.split(f'<a name="{slug}"></a>')[1].split('<a name="')[0]
            rows = [p for p in self.rows if slug in p["areas"]]
            self.assertTrue(rows, slug)
            self.assertEqual({p["url"] for p in rows},
                             {r["url"] for r in self.find(area=slug, kind="projects")})
            for p in rows:
                self.assertEqual(section.count(f"]({p['url']})"), 1)
                for link in p["links"]:
                    self.assertEqual(link["url"] in section, slug in link["areas"])

    def test_cross_listed_projects_and_scoped_links(self):
        by_term = self.find("随机矩阵", kind="projects")
        self.assertIn("HighDimProb", {p["project"] for p in by_term})
        self.assertEqual({p["repo"] for p in by_term},
                         {p["repo"] for p in self.find(area="random-matrices", kind="projects")})
        self.assertTrue(self.find("次高斯", area="concentration", kind="links"))
        self.assertFalse(self.find("次高斯", area="random-matrices", kind="links"))
        for slug in ("coloring", "incidence", "erdos"):
            self.assertTrue(self.find("173", area=slug, owner="plasma-ai"))
        self.assertTrue(self.find("Mahler", topic="geometry", owner="OpenAI"))
        self.assertFalse(self.find("Mahler", topic="combinatorics", owner="OpenAI"))
        self.assertTrue(self.find("treewidth", topic="combinatorics", owner="OpenAI"))
        self.assertEqual(len(self.find("openai/math", kind="projects")), 1)
        for terms in (["随机矩阵"], ["random", "matrix"], ["random", "matrices"]):
            matches = self.find(*terms)
            self.assertEqual({h["repo"] for h in matches}, {p["repo"] for p in by_term})
            self.assertTrue(all("random-matrices" in h["areas"] for h in matches))

    def test_generated_files_and_navigation(self):
        self.assertEqual(json.loads(self.outputs["catalog.json"]), self.rows)
        self.assertEqual({p["category"] for p in self.rows}, set(TOPICS))
        for name, expected in self.outputs.items():
            path = ROOT / name
            self.assertEqual(path.read_text(encoding="utf-8"), expected, name)

    def test_internal_document_links(self):
        for path in [*ROOT.glob("*.md"), *(ROOT / "docs").glob("*.md")]:
            text = path.read_text(encoding="utf-8")
            for href in re.findall(r"\]\(([^)]+)\)", text):
                u = urlsplit(href)
                if u.scheme:
                    continue
                target = path.parent / u.path if u.path else path
                self.assertTrue(target.is_dir() if u.path.endswith("/") else target.is_file(), href)
                if u.fragment:
                    content = target.read_text(encoding="utf-8")
                    headings = re.findall(r"^## (.+)$", content, re.M)
                    anchors = re.findall(r'<a name="([^"]+)"></a>', content)
                    anchors.extend(s.lower().replace(" ", "-") for s in headings)
                    self.assertEqual(anchors.count(u.fragment), 1, href)


if __name__ == "__main__":
    unittest.main()
