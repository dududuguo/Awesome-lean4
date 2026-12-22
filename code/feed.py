"""Atom feed of CHANGELOG.md, one entry per dated batch."""

import html
import re
from urllib.parse import urljoin

from catalog import ROOT

REPO = "https://github.com/dududuguo/Awesome-lean4"
BASE = f"{REPO}/blob/main/"
FEED = "https://raw.githubusercontent.com/dududuguo/Awesome-lean4/main/feed.xml"
INLINE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)|`([^`]+)`|\*\*([^*]+)\*\*")


def batches(text):
    """Yield (date, bullet lines) for each '## YYYY-MM-DD' section, newest first as written."""
    for block in re.split(r"^## ", text, flags=re.M)[1:]:
        heading, _, body = block.partition("\n")
        date = heading.strip()
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
            raise ValueError(f"Changelog headings must be dates: {date}")
        items = [line[2:].strip() for line in body.splitlines() if line.startswith("- ")]
        if not items:
            raise ValueError(f"Empty changelog entry: {date}")
        yield date, items


def inline_html(text):
    """Escape Markdown text and turn links, code and bold into HTML with absolute URLs."""
    out, pos = [], 0
    for match in INLINE.finditer(text):
        out.append(html.escape(text[pos:match.start()]))
        label, url, code, bold = match.groups()
        if label:
            href = url if url.startswith(("https://", "http://")) else urljoin(BASE, url)
            out.append(f'<a href="{html.escape(href)}">{inline_html(label)}</a>')
        elif code:
            out.append(f"<code>{html.escape(code)}</code>")
        else:
            out.append(f"<strong>{inline_html(bold)}</strong>")
        pos = match.end()
    out.append(html.escape(text[pos:]))
    return "".join(out)


def atom():
    entries = list(batches((ROOT / "CHANGELOG.md").read_text(encoding="utf-8")))
    lines = ['<?xml version="1.0" encoding="utf-8"?>',
             '<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="zh-CN">',
             "  <title>Awesome Lean 4 · 更新日志</title>",
             "  <subtitle>New Lean 4 projects, declaration links and tools in Awesome Lean 4</subtitle>",
             f"  <id>{REPO}</id>",
             f'  <link rel="self" href="{FEED}"/>',
             f'  <link rel="alternate" href="{BASE}CHANGELOG.md"/>',
             f"  <updated>{max(date for date, _ in entries)}T00:00:00Z</updated>",
             "  <author><name>Awesome Lean 4</name></author>"]
    for date, items in entries:
        body = "<ul>" + "".join(f"<li>{inline_html(item)}</li>" for item in items) + "</ul>"
        lines += ["  <entry>",
                  f"    <title>{date} 更新</title>",
                  f"    <id>tag:github.com,{date}:dududuguo/Awesome-lean4/changelog/{date}</id>",
                  f'    <link rel="alternate" href="{BASE}CHANGELOG.md#{date}"/>',
                  f"    <updated>{date}T00:00:00Z</updated>",
                  f'    <content type="html">{html.escape(body, quote=False)}</content>',
                  "  </entry>"]
    lines.append("</feed>")
    return "\n".join(lines) + "\n"
