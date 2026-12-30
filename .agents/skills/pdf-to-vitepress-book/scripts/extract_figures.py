#!/usr/bin/env python3
"""从 PDF 渲染并裁剪插图，按图号归档到 <docs>/public/figures/<chapter-dir>/。

用法:
  python extract_figures.py --book books/<slug>/book.json [--docs-dir DIR] [--source-dir DIR]

输出:
  <docs_dir>/public/figures/<figdir>/<figure|table>-<num>.png
  <source_dir>/figure_map.json   {"Figure 1.1": {"path": "/figures/ch01/figure-1-1.png", "page": 25, "caption": ...}}

版面参数（页面几何、正文字体/字号、图注格式、章节范围、图目录）全部来自 book.json。
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pymupdf

from common import Book

DEFAULT_ZOOM = 2.2


def gather_xs(page, blocks, top, bottom, left_margin):
    """收集 [top, bottom) 区间内文字块/矢量绘制/位图的左右边界候选。"""
    xs, x2s = [], []
    sub = [q for q in blocks if top - 3 <= q[1] < bottom]
    xs += [q[0] for q in sub if q[0] > left_margin]
    x2s += [q[2] for q in sub if q[0] > left_margin]
    for d in page.get_drawings():
        r = d["rect"]
        if top - 3 <= r.y0 < bottom and r.x0 > left_margin:
            xs.append(r.x0)
            x2s.append(r.x1)
    for info in page.get_image_info():
        r = pymupdf.Rect(info["bbox"])
        if top - 3 <= r.y0 < bottom and r.x0 > left_margin:
            xs.append(r.x0)
            x2s.append(r.x1)
    return xs, x2s


def make_clip(page, blocks, top, bottom, left_margin, right_margin, max_height, filter_bottom=None):
    if bottom - top < 15 or bottom - top > max_height:
        return None
    xs, x2s = gather_xs(page, blocks, top,
                        filter_bottom if filter_bottom is not None else bottom, left_margin)
    left = max(left_margin, min(xs) - 6) if xs else left_margin
    right = min(right_margin, max(x2s) + 6) if x2s else right_margin
    if right - left < 60:
        return None
    return pymupdf.Rect(left, top, right, bottom)


def main():
    ap = argparse.ArgumentParser(description="从 PDF 裁剪插图并生成 figure_map.json")
    ap.add_argument("--book", required=True, help="book.json 路径或书目录")
    ap.add_argument("--docs-dir", help="覆盖 book.json 的 docs_dir（图片输出到其 public/figures/）")
    ap.add_argument("--source-dir", help="覆盖 book.json 的 source_dir（figure_map.json 输出位置）")
    ap.add_argument("--zoom", type=float, help="渲染放大倍数（默认 2.2，可由 book.json page.figure_zoom 设置）")
    args = ap.parse_args()

    book = Book(args.book)
    docs_dir = Path(args.docs_dir).resolve() if args.docs_dir else book.docs_dir
    source_dir = Path(args.source_dir).resolve() if args.source_dir else book.source_dir
    pg = book.page
    zoom = args.zoom or pg.get("figure_zoom") or DEFAULT_ZOOM
    left_margin = pg.get("left_margin", 0)
    right_margin = pg.get("right_margin", pg.get("width", 0))
    top_margin = pg.get("top_margin", 0)
    max_height = (pg.get("height") or 100000) * 0.8

    doc = pymupdf.open(str(book.pdf_path))
    figure_map = {}
    count = 0

    for ch in book.chapters():
        figdir = book.chapter_figure_dir(ch)
        if not figdir:
            continue
        out_dir = docs_dir / "public" / "figures" / figdir
        for pno in range(ch["start"], ch["end"] + 1):
            page = doc[pno - 1]
            blocks = sorted(
                [b for b in page.get_text("blocks") if b[6] == 0],
                key=lambda b: (b[1], b[0]),
            )
            body_spans = []
            for blk in page.get_text("dict")["blocks"]:
                for line in blk.get("lines", []):
                    for sp in line.get("spans", []):
                        body_spans.append((pymupdf.Rect(sp["bbox"]), sp["font"], sp["size"]))

            for idx, b in enumerate(blocks):
                text = " ".join(b[4].split())
                cap = book.parse_caption(text)
                if not cap:
                    continue
                kind, label, num, _rest = cap
                cap_y = b[1]

                # 情况 A：图在注上方（常见）
                top = top_margin
                for prev in reversed(blocks[:idx]):
                    if prev[3] >= cap_y - 5:
                        continue
                    r = pymupdf.Rect(prev[:4])
                    if any(book.is_body(f, s) and (sr & r).get_area() > 0
                           for sr, f, s in body_spans):
                        top = prev[3] + 3
                        break
                clip = make_clip(page, blocks[:idx], top, cap_y - 4,
                                 left_margin, right_margin, max_height,
                                 filter_bottom=cap_y - 2)

                # 情况 B：图在注下方（表注常在表上方）
                if clip is None:
                    top_b = b[3] + 3
                    bottom_b = None
                    for nxt in blocks[idx + 1:]:
                        if nxt[1] < b[3]:
                            continue
                        r = pymupdf.Rect(nxt[:4])
                        if any(book.is_body(f, s) and (sr & r).get_area() > 0
                               for sr, f, s in body_spans):
                            bottom_b = nxt[1] - 3
                            break
                    if bottom_b is not None:
                        clip = make_clip(page, blocks[idx + 1:], top_b, bottom_b,
                                         left_margin, right_margin, max_height)

                if clip is None:
                    continue

                pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=clip, alpha=False)
                out_dir.mkdir(parents=True, exist_ok=True)
                fname = f"{kind}-{num.lower().replace('.', '-')}.png"
                pix.save(str(out_dir / fname))
                figure_map[f"{label} {num}"] = {
                    "path": f"/figures/{figdir}/{fname}",
                    "page": pno,
                    "caption": text,
                }
                count += 1

    source_dir.mkdir(parents=True, exist_ok=True)
    map_path = source_dir / "figure_map.json"
    map_path.write_text(json.dumps(figure_map, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"extracted {count} figures -> {docs_dir / 'public' / 'figures'}")
    print(f"figure_map -> {map_path}")


if __name__ == "__main__":
    main()
