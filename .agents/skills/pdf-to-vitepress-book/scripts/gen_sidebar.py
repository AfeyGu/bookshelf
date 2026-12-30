#!/usr/bin/env python3
"""从 book.json 的 chapters 生成 VitePress 侧栏模块（sidebar.generated.mts）。

用法:
  python gen_sidebar.py --book books/<slug>/book.json [--out PATH] [--dry-run]

默认输出: <docs_dir>/.vitepress/sidebar.generated.mts
在 config.mts 里引用：
    import sidebar from './sidebar.generated.mts'
    ...
    themeConfig: { sidebar, ... }
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from common import Book

DEFAULT_GROUP_LABELS = {
    "zh": {"front": "卷首", "chapter": "正文", "appendix": "附录"},
    "en": {"front": "Front Matter", "chapter": "Chapters", "appendix": "Appendices"},
}


def group_labels(book):
    labels = dict(DEFAULT_GROUP_LABELS.get(book.target_lang, DEFAULT_GROUP_LABELS["en"]))
    labels.update(book.data.get("sidebar_groups") or {})
    return labels


def build_sidebar(book):
    labels = group_labels(book)
    groups = []
    by_kind = {}
    for ch in book.chapters():
        kind = ch.get("kind", "chapter")
        if kind not in by_kind:
            by_kind[kind] = []
            groups.append((kind, by_kind[kind]))
        rel = book.chapter_relpath(ch).as_posix()[:-3]  # 去掉 .md
        by_kind[kind].append({
            "text": ch.get("title") or ch["slug"],
            "link": "/" + rel,
        })
    return [{"text": labels.get(kind, kind), "items": items} for kind, items in groups]


def main():
    ap = argparse.ArgumentParser(description="book.json chapters → VitePress sidebar")
    ap.add_argument("--book", required=True)
    ap.add_argument("--out", help="输出路径（默认 <docs_dir>/.vitepress/sidebar.generated.mts）")
    ap.add_argument("--dry-run", action="store_true", help="只打印，不写文件")
    args = ap.parse_args()

    book = Book(args.book)
    sidebar = build_sidebar(book)
    text = "export default " + json.dumps(sidebar, ensure_ascii=False, indent=2) + "\n"

    if args.dry_run:
        print(text)
        return

    out = Path(args.out).resolve() if args.out else book.docs_dir / ".vitepress" / "sidebar.generated.mts"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"-> {out}")
    print("在 config.mts 里：import sidebar from './sidebar.generated.mts'，然后 themeConfig 里写 sidebar,")


if __name__ == "__main__":
    main()
