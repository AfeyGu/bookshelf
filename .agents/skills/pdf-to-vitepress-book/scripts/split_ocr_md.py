#!/usr/bin/env python3
"""OCR 整本 md → 按 book.json 的 chapters 切章（OCR 路径的 build_source 替代品）。

用法:
  python split_ocr_md.py --book books/<slug>/book.json --md <OCR合并版.md> [--out-dir DIR]

- 章节起点：按 chapter["title"] 找 `#+ <标题>` 行（自动去掉 "CHAPTER N " 前缀）。
- 章节终点：下一章起点前；最后一章止于后置内容（Symbol Index / Index / Photo Credits 等）。
- 第一个章节之前的前置内容（封面/版权/目录）不输出。
- 图片引用 `](images/xxx)` 改写为 `](/images/xxx)`（配合 VitePress docs/public/images）。
- 输出 <out_dir>/<与 docs 相同相对路径>.md（默认 out_dir = source_dir）。
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from common import Book

BACK_MATTER_RE = re.compile(
    r"^#{1,3}\s*(symbol index|index|photo credits|bibliography|references|glossary)\s*$",
    re.I,
)
PHOTO_CREDITS_START_RE = re.compile(r"^\\?-\s*page\s+1\s*:")


def heading_name(title):
    """从章节 title（如 "CHAPTER 1 Vector Spaces"）得到 md 里的标题文本。"""
    t = re.sub(r"^(?:chapter\s+)?\d+\s+", "", title.strip(), flags=re.I).strip()
    return t or title.strip()


def main():
    ap = argparse.ArgumentParser(description="OCR 整本 md → 按 book.json chapters 切章")
    ap.add_argument("--book", required=True, help="book.json 路径或书目录")
    ap.add_argument("--md", required=True, help="OCR 出来的整本 md（如 <slug>_合并版.md）")
    ap.add_argument("--out-dir", help="覆盖输出目录（默认 book.json 的 source_dir）")
    args = ap.parse_args()

    book = Book(args.book)
    md_path = Path(args.md).resolve()
    out_dir = Path(args.out_dir).resolve() if args.out_dir else book.source_dir
    lines = md_path.read_text(encoding="utf-8").splitlines()

    chapters = book.chapters()
    starts = []
    pos = 0
    for ch in chapters:
        name = heading_name(ch["title"])
        idx = None
        for i in range(pos, len(lines)):
            m = re.match(r"^#{1,4}\s*(.+?)\s*$", lines[i])
            if m and m.group(1).strip().lower() == name.lower():
                idx = i
                break
        if idx is None:
            raise SystemExit(f"找不到章节标题 `{ch['title']}`（{name}）的 md 行；可手工调 book.json 的 title")
        starts.append(idx)
        pos = idx + 1

    for i, ch in enumerate(chapters):
        start = starts[i]
        end = starts[i + 1] if i + 1 < len(chapters) else len(lines)
        if i + 1 == len(chapters):
            for j in range(start + 1, end):
                if BACK_MATTER_RE.match(lines[j]) or PHOTO_CREDITS_START_RE.match(lines[j]):
                    end = j
                    break
        text = "\n".join(lines[start:end]).strip() + "\n"
        text = text.replace("](images/", "](/images/")
        out_path = out_dir / book.chapter_relpath(ch)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text, encoding="utf-8")
        print(f"{ch['slug']:52s} lines {start + 1:5d}-{end:5d}  chars={len(text):7d}")
    print(f"-> {out_dir}")


if __name__ == "__main__":
    main()
