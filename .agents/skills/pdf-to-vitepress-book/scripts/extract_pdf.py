#!/usr/bin/env python3
"""PDF → docs-source 的通用输入：book.md（按页 marker 的 markdown）+ structure.json（字体/字号/坐标）。

用法:
  python extract_pdf.py --book books/<slug>/book.json [--source-dir DIR] [--pages START-END]

输出（默认写到 book.json 的 source_dir，即 books/<slug>/docs-source/）:
  book.md          每页一段，`<!-- Page N -->` 分隔（N 为 1-based PDF 页号）
  structure.json   {"sections": [{"index": 0-based, "blocks": [
                      {"type": "text", "text": ..., "runs": [
                          {"font": ..., "size_points": ..., "box": {"x":..., "y":...}, "text": ...}]}]}]}

依赖: pymupdf (PyMuPDF 1.24+ / 2.x) 与 pymupdf4llm（用于 markdown 版面还原）。
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pymupdf
import pymupdf4llm

from common import Book


def build_structure(doc, page_numbers):
    """把 pymupdf 的 text dict 压成下游脚本用的 structure（sections/blocks/runs）。"""
    sections = []
    for pno in page_numbers:
        page = doc[pno - 1]
        blocks = []
        for b in page.get_text("dict").get("blocks", []):
            if b.get("type", 0) != 0:  # 0 = text block，图片块跳过
                continue
            runs = []
            for line in b.get("lines", []):
                for sp in line.get("spans", []):
                    text = sp.get("text", "")
                    if not text.strip():
                        continue
                    x0, y0 = sp.get("bbox", (0, 0, 0, 0))[:2]
                    runs.append({
                        "font": sp.get("font", ""),
                        "size_points": round(float(sp.get("size", 0)), 2),
                        "box": {"x": round(float(x0), 2), "y": round(float(y0), 2)},
                        "text": text,
                    })
            if runs:
                blocks.append({
                    "type": "text",
                    "text": "".join(r["text"] for r in runs),
                    "runs": runs,
                })
        sections.append({"index": pno - 1, "blocks": blocks})
    return {"sections": sections}


def parse_page_range(spec, total):
    if not spec:
        return list(range(1, total + 1))
    m = spec.split("-")
    a = int(m[0]) if m[0] else 1
    b = int(m[1]) if len(m) > 1 and m[1] else total
    return list(range(max(1, a), min(total, b) + 1))


def main():
    ap = argparse.ArgumentParser(description="PDF → book.md + structure.json")
    ap.add_argument("--book", required=True, help="book.json 路径或书目录")
    ap.add_argument("--source-dir", help="覆盖 book.json 的 source_dir")
    ap.add_argument("--pages", help="只处理这些页，如 1-20（调试用，默认全书）")
    args = ap.parse_args()

    book = Book(args.book)
    out_dir = Path(args.source_dir).resolve() if args.source_dir else book.source_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    doc = pymupdf.open(str(book.pdf_path))
    page_numbers = parse_page_range(args.pages, doc.page_count)

    chunks = pymupdf4llm.to_markdown(doc, pages=[p - 1 for p in page_numbers], page_chunks=True)
    by_page = {}
    for c in chunks:
        meta = c.get("metadata") or {}
        pno = meta.get("page_number")
        if pno is None:
            continue
        by_page[int(pno)] = (c.get("text") or "").strip("\n")

    md_parts = []
    for pno in page_numbers:
        md_parts.append(f"<!-- Page {pno} -->\n{by_page.get(pno, '')}\n")
    md_text = "\n".join(md_parts)

    (out_dir / "book.md").write_text(md_text, encoding="utf-8")

    structure = build_structure(doc, page_numbers)
    (out_dir / "structure.json").write_text(
        json.dumps(structure, ensure_ascii=False), encoding="utf-8"
    )

    print(f"pages: {len(page_numbers)}  book.md: {len(md_text)} chars  "
          f"structure json: {(out_dir / 'structure.json').stat().st_size} bytes")
    print(f"-> {out_dir}")


if __name__ == "__main__":
    main()
