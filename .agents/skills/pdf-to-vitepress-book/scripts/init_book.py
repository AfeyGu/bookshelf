#!/usr/bin/env python3
"""从 PDF 自动探测并生成 book.json 草稿 + 体检报告（Step 0 的前置体检）。

用法:
  python init_book.py <pdf> [--slug SLUG] [--out book.json] [--report report.md] [--force]

产出：
  - book.json 草稿（章节、字体、字号阈值、图注格式、页面几何、页眉页脚、代码语言）
  - 体检报告（stdout；--report 可存文件）

草稿必须人工/Agent 复核后再用于后续脚本（Step 0 的验收门：章节清单已锁定）。
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
from collections import Counter
from pathlib import Path

import pymupdf

# 一级书签里明显不是正文章节的条目
SKIP_TITLE_RE = re.compile(
    r"^(contents|brief contents|table of contents|cover|title page|copyright|"
    r"index|symbol index|photo credits|bibliography|references)\b",
    re.I,
)

CAPTION_SCAN = re.compile(
    r"^(?P<label>Figure|Fig\.|FIGURE|Table|Tab\.|TABLE|图|表)\s*"
    r"(?P<num>(?:[A-Za-z]\.)?\d+(?:[.\-–]\d+)*)\b"
)

MONO_FONT_RE = re.compile(
    r"(courier|mono|consol|menlo|fixed|typewriter|inconsolata|\bcode\b|sourcecode|hack)",
    re.I,
)


def slugify(s):
    s = s.lower().strip()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[\s_]+", "-", s).strip("-")
    return s[:64]


def number_shape(num):
    """把观测到的图号（1.1 / A.1 / 1-1 / 3）归纳成正则形状。"""
    if re.fullmatch(r"[A-Za-z]\.\d+", num):
        return r"[A-Za-z]\.\d+"
    if re.fullmatch(r"\d+(?:\.\d+)+", num):
        return r"\d+(?:\.\d+)+"
    if re.fullmatch(r"\d+-\d+", num):
        return r"\d+-\d+"
    if re.fullmatch(r"\d+", num):
        return r"\d+"
    return re.escape(num)


def propose_chapters(doc, toc_level=1):
    """从书签生成章节草稿：[{slug, title, start, end, kind}]。

    - toc_level：取哪一级书签当章节（默认 1）
    - 章节边界用「该级所有书签（含被跳过的 Contents/Index 等）」计算，避免尾部索引并入末章
    - 「CHAPTER 1」这种只有编号的书签，用它的子书签补名字
    - 没有书签时退化为解析目录页文本
    """
    toc = doc.get_toc()
    if not toc:
        return propose_chapters_from_contents(doc)

    level_entries = [(idx, str(title).strip(), page)
                     for idx, (lv, title, page) in enumerate(toc) if lv == toc_level]
    if not level_entries:
        return propose_chapters_from_contents(doc)

    def subtitle_after(toc_idx):
        for j in range(toc_idx + 1, len(toc)):
            lv, t, _p = toc[j]
            if lv <= toc_level:
                break
            if str(t).strip():
                return str(t).strip()
        return ""

    kept = []
    for idx, title, page in level_entries:
        if SKIP_TITLE_RE.match(title):
            continue
        if page < 1 or page > doc.page_count:
            continue
        kept.append((idx, title, page))

    chapters = []
    for i, (idx, title, page) in enumerate(kept):
        later = [p for (_i, _t, p) in level_entries if p > page]
        end = min(later) - 1 if later else doc.page_count
        kind = "front"
        slug = slugify(title)
        m = re.match(r"^(?:chapter\s+)?(\d+)\s*(.*)$", title, re.I)
        if m:
            kind = "chapter"
            num, name = int(m.group(1)), m.group(2).strip()
            if not name:
                name = subtitle_after(idx)
                if name:
                    title = f"{title} {name}"
            slug = f"{num:02d}" + (f"-{slugify(name)}" if name else "")
        else:
            m = re.match(r"^appendix\s+([A-Za-z])[\s\W]*(.*)$", title, re.I)
            if m:
                kind = "appendix"
                name = m.group(2).strip()
                slug = f"{m.group(1).lower()}" + (f"-{slugify(name)}" if name else "")
        chapters.append({
            "slug": slug or f"section-{i + 1}",
            "title": title,
            "start": page,
            "end": end,
            "kind": kind,
        })
    return chapters


CONTENTS_LINE_RE = re.compile(r"^(?:chapter\s+)?(\d+)\s+(.+?)\s+(\d{1,3})$", re.I)


def propose_chapters_from_contents(doc):
    """无书签时的退化方案：从目录页文本粗提章节草稿（标题 + 页码），页码需人工核对。"""
    n = doc.page_count
    lines = []
    for i in range(min(n, 30)):
        t = doc[i].get_text()
        if "contents" in t.lower() or "目录" in t:
            lines.extend(t.split("\n"))

    seen, entries = set(), []
    for raw in lines:
        s = " ".join(raw.split())
        m = CONTENTS_LINE_RE.match(s)
        if not m:
            continue
        num, title, page = int(m.group(1)), m.group(2).strip(), int(m.group(3))
        key = (num, title)
        if key in seen:
            continue
        seen.add(key)
        entries.append((num, title, page))

    if not entries:
        return []

    chapters = []
    for num, title, page in entries:
        # 目录页给的是印刷页码：在正文里搜标题，尽量回找 PDF 页
        key = " ".join(title.split())[:40].lower()
        found = None
        if key:
            for i in range(n):
                if key in " ".join(doc[i].get_text().split()).lower():
                    found = i + 1
                    break
        chapters.append({
            "slug": f"{num:02d}-{slugify(title)}",
            "title": f"{num} {title}",
            "start": found or page,
            "end": None,
            "kind": "chapter",
        })
    chapters.sort(key=lambda c: c["start"])
    for i, c in enumerate(chapters):
        c["end"] = chapters[i + 1]["start"] - 1 if i + 1 < len(chapters) else n
    return chapters


def scan(doc):
    """一次遍历，收集字体/字号、页面几何、页眉页脚候选、图注、文字层质量。"""
    n = doc.page_count
    dims = Counter((round(p.rect.width, 1), round(p.rect.height, 1)) for p in doc)
    W, H = dims.most_common(1)[0][0]

    font_chars = Counter()          # font family -> chars
    size_chars = Counter()          # size -> chars
    block_x0, block_x1 = [], []
    mono_widths = []
    mono_text = []
    sig_pages = {}
    caption_labels = Counter()
    caption_shapes = Counter()
    caption_kinds = {}
    total_chars = 0
    replacement_chars = 0
    control_chars = 0
    cjk_chars = 0
    latin_chars = 0
    sample = ""
    bad_pages = set()

    for i in range(n):
        page = doc[i]
        d = page.get_text("dict")
        for b in d.get("blocks", []):
            if b.get("type") != 0:
                continue
            bbox = b.get("bbox")
            if bbox:
                block_x0.append(bbox[0])
                block_x1.append(bbox[2])
            btext_parts = []
            for line in b.get("lines", []):
                ltext = "".join(sp.get("text", "") for sp in line.get("spans", []))
                btext_parts.append(ltext)
                txt = ltext.strip()
                if txt:
                    y0, y1 = line["bbox"][1], line["bbox"][3]
                    in_band = y0 < H * 0.09 or y1 > H * 0.91
                    if in_band:
                        sig = re.sub(r"\d+", "#", " ".join(txt.split()))
                        sig_pages.setdefault(sig, set()).add(i)
                    elif not sample and len(txt) > 30:
                        sample = txt[:120]
                for sp in line.get("spans", []):
                    t = sp.get("text", "")
                    if not t:
                        continue
                    total_chars += len(t)
                    replacement_chars += t.count("\ufffd")
                    ctrl = sum(1 for c in t if ord(c) < 32 and c not in "\n\r\t")
                    control_chars += ctrl
                    if "\ufffd" in t or ctrl:
                        bad_pages.add(i + 1)
                    cjk_chars += sum(1 for c in t if "\u4e00" <= c <= "\u9fff")
                    latin_chars += sum(1 for c in t if ("a" <= c <= "z") or ("A" <= c <= "Z"))
                    fam = str(sp.get("font", "")).split("-")[0]
                    font_chars[fam] += len(t)
                    size_chars[round(float(sp.get("size", 0)), 1)] += len(t)
                    if MONO_FONT_RE.search(str(sp.get("font", ""))):
                        mono_text.append(t)
                        w = sp["bbox"][2] - sp["bbox"][0]
                        if len(t.strip()) > 3 and w > 0:
                            mono_widths.append(w / len(t))
            text = " ".join(btext_parts).strip()
            if text:
                m = CAPTION_SCAN.match(text)
                if m and len(text) < 600 and not text[m.end():].strip()[:1].islower():
                    label, num = m.group("label"), m.group("num")
                    caption_labels[label] += 1
                    caption_shapes[number_shape(num)] += 1
                    kind = "table" if label.lower().startswith(("table", "tab", "表")) else "figure"
                    caption_kinds.setdefault(kind, Counter())[label] += 1

    return {
        "page_count": n, "width": W, "height": H,
        "font_chars": font_chars, "size_chars": size_chars,
        "block_x0": block_x0, "block_x1": block_x1,
        "mono_widths": mono_widths, "mono_text": "\n".join(mono_text)[:200000],
        "sig_pages": sig_pages,
        "caption_labels": caption_labels, "caption_shapes": caption_shapes,
        "caption_kinds": caption_kinds,
        "total_chars": total_chars, "replacement_chars": replacement_chars,
        "control_chars": control_chars, "cjk_chars": cjk_chars,
        "latin_chars": latin_chars, "sample": sample, "bad_pages": bad_pages,
    }


def pct(values, p):
    if not values:
        return 0.0
    v = sorted(values)
    return v[min(len(v) - 1, int(len(v) * p))]


def guess_code_langs(mono_text):
    """从等宽字体文本粗猜代码语言（仅当存在等宽字体时）。"""
    if not mono_text.strip():
        return []
    s = mono_text
    if re.search(r"^\s*(def\s+\w+\s*\(|class\s+\w+\s*[:(]|import\s+\w+|from\s+\w+\s+import)", s, re.M):
        return ["python"]
    if re.search(r"\b(function\s+\w+\s*\(|const\s+\w+\s*=|=>|console\.)", s):
        return ["javascript"]
    if re.search(r"\b(public\s+class|System\.out|import\s+java\.)", s):
        return ["java"]
    if re.search(r"^\s*#include\s*[<\"]", s, re.M):
        return ["c"]
    if re.search(r"\bfunc\s+\w+\s*\(|\bpackage\s+\w+", s):
        return ["go"]
    if re.search(r"\bfn\s+\w+\s*\(|\blet\s+mut\b", s):
        return ["rust"]
    return []


def build_book(args, doc, stats, chapters):
    families = [f for f, _ in stats["font_chars"].most_common()]
    mono_families = [f for f in families if MONO_FONT_RE.search(f)]
    non_mono = [f for f in families if f not in mono_families]

    body_fonts = non_mono[:3]
    mono_fonts = mono_families[:2]

    body_size = stats["size_chars"].most_common(1)[0][0] if stats["size_chars"] else 10.0
    body_min_size = round(body_size * 0.93, 1)
    noise_max_size = round(body_size * 0.76, 1)

    mono_w = round(statistics.median(stats["mono_widths"]), 2) if stats["mono_widths"] else None

    left = round(pct(stats["block_x0"], 0.01))
    right = round(pct(stats["block_x1"], 0.99))
    top = round(stats["height"] * 0.06)

    labels = stats["caption_labels"]
    fig_labels = [l for l in stats["caption_kinds"].get("figure", {})]
    tab_labels = [l for l in stats["caption_kinds"].get("table", {})]
    number_pattern = None
    if stats["caption_shapes"]:
        number_pattern = "|".join(sh for sh, _ in stats["caption_shapes"].most_common())

    patterns = []
    for sig, pages in sorted(stats["sig_pages"].items(), key=lambda kv: -len(kv[1]))[:20]:
        if len(pages) >= max(3, int(stats["page_count"] * 0.2)):
            if re.fullmatch(r"#+", sig):
                continue  # 纯数字行由通用规则处理
            pat = "^" + re.escape(sig).replace(r"\#", r"\d+") + "$"
            patterns.append(pat)

    if stats["cjk_chars"] > stats["latin_chars"]:
        source_lang = "zh"
    else:
        source_lang = "en"

    book = {
        "slug": args.slug or slugify(Path(doc.name).stem),
        "title": "",
        "pdf": Path(doc.name).name,
        "source_lang": source_lang,
        "target_lang": "zh" if source_lang == "en" else "",
        "translate": True,
        "docs_dir": "docs",
        "source_dir": "docs-source",
        "chapters": chapters,
        "fonts": {
            "body": body_fonts,
            "mono": mono_fonts,
            "noise_max_size": noise_max_size,
            "body_min_size": body_min_size,
        },
        "captions": {
            "figure": fig_labels,
            "table": tab_labels,
            "number_pattern": number_pattern or r"\d+(?:\.\d+)?",
        },
        "page": {
            "width": stats["width"],
            "height": stats["height"],
            "left_margin": left,
            "right_margin": right,
            "top_margin": top,
            "mono_char_width": mono_w or 4.6,
        },
        "header_footer_patterns": patterns,
        "code": {"languages": guess_code_langs(stats["mono_text"])},
        "glossary": None,
    }
    return book


def compress_ranges(pages):
    """把页码集合压成 '19-20, 33, 40-45' 形式。"""
    if not pages:
        return ""
    s = sorted(set(pages))
    out, start, prev = [], s[0], s[0]
    for p in s[1:]:
        if p == prev + 1:
            prev = p
            continue
        out.append(f"{start}" if start == prev else f"{start}-{prev}")
        start = prev = p
    out.append(f"{start}" if start == prev else f"{start}-{prev}")
    return ", ".join(out)


def make_report(doc, stats, chapters, book):
    lines = []
    add = lines.append
    add("# book.json 探测报告（草稿，需人工复核）")
    add("")
    add(f"- 页数：{stats['page_count']}，页面尺寸：{stats['width']} × {stats['height']} pt")
    add(f"- 书签：{len(doc.get_toc())} 条")
    add("")
    add("## 文字层体检")
    add(f"- 总字符数：{stats['total_chars']}")
    add(f"- U+FFFD 替换符：{stats['replacement_chars']}，控制字符：{stats['control_chars']}，"
        f"CJK：{stats['cjk_chars']}，拉丁：{stats['latin_chars']}")
    if stats["total_chars"] == 0:
        add("- **无文字层（扫描件）**：脚本流程不适用，需先 OCR。")
    elif stats["replacement_chars"] > 0 or stats["control_chars"] > max(20, stats["total_chars"] * 0.0005):
        add("- **文字层可疑**：出现替换符/控制字符，可能有字体编码缺陷；请抽样核对（必要时走 OCR）。")
        if stats.get("bad_pages"):
            add(f"- 可疑页：{compress_ranges(stats['bad_pages'])}")
    else:
        add("- 文字层正常（未见明显编码缺陷）。")
    if stats["sample"]:
        add(f"- 抽样文本：{stats['sample']}")
    add("")
    add("## 章节草稿（来自书签；需对照目录页确认）")
    if not chapters:
        add("")
        add("> **未能从书签/目录页识别章节**：请人工填写 `chapters`（见 SKILL Step 0）。")
    add("")
    add("| slug | kind | start | end | title |")
    add("|---|---|---|---|---|")
    for c in chapters:
        add(f"| {c['slug']} | {c['kind']} | {c['start']} | {c['end']} | {c['title']} |")
    add("")
    add("## 字体 / 字号（按字符数）")
    add("")
    for f, n in stats["font_chars"].most_common(10):
        add(f"- {f}: {n}")
    add("")
    for s, n in stats["size_chars"].most_common(10):
        add(f"- {s}pt: {n}")
    add("")
    add(f"→ 建议 `fonts.body`={book['fonts']['body']}，`fonts.mono`={book['fonts']['mono']}，"
        f"`noise_max_size`={book['fonts']['noise_max_size']}，`body_min_size`={book['fonts']['body_min_size']}")
    add("")
    add("## 页面几何")
    add(f"→ left_margin={book['page']['left_margin']}，right_margin={book['page']['right_margin']}，"
        f"top_margin={book['page']['top_margin']}，mono_char_width={book['page']['mono_char_width']}")
    add("")
    add("## 图注")
    add(f"- 图/表 标签：{dict(stats['caption_labels'])}")
    add(f"- 编号形状：{dict(stats['caption_shapes'])}")
    add(f"→ `captions.figure`={book['captions']['figure']}，`captions.table`={book['captions']['table']}，"
        f"`number_pattern`={book['captions']['number_pattern']}")
    add("")
    add("## 页眉页脚候选（≥20% 页面的页眉/页脚行）")
    if book["header_footer_patterns"]:
        for p in book["header_footer_patterns"]:
            add(f"- `{p}`")
    else:
        add("- （无）")
    add("")
    add("## 代码")
    add(f"→ `code.languages`={book['code']['languages']}"
        + ("" if book["code"]["languages"] else "（未探测到等宽字体或未能判断语言）"))
    add("")
    add("## 需人工确认")
    add("- 章节清单（slug/kind/起止页）是否与目录一致")
    add("- `font` / `字号阈值` / `页面几何` 是否合理（可抽样回对裁剪效果）")
    add("- `captions` 格式、`header_footer_patterns` 是否该增删")
    add("- 是否翻译、target_lang、书名 title")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description="PDF → book.json 草稿 + 体检报告")
    ap.add_argument("pdf")
    ap.add_argument("--slug", help="书籍目录名/slug（默认取 PDF 文件名）")
    ap.add_argument("--out", help="book.json 输出路径（默认 <pdf 同目录>/book.json）")
    ap.add_argument("--report", help="体检报告输出路径（markdown）")
    ap.add_argument("--toc-level", type=int, default=1, help="用哪一级书签当章节（默认 1）")
    ap.add_argument("--force", action="store_true", help="覆盖已存在的 book.json")
    args = ap.parse_args()

    pdf = Path(args.pdf).resolve()
    if not pdf.is_file():
        raise SystemExit(f"找不到 PDF: {pdf}")
    out = Path(args.out).resolve() if args.out else pdf.parent / "book.json"
    if out.exists() and not args.force:
        raise SystemExit(f"{out} 已存在；加 --force 覆盖")

    doc = pymupdf.open(str(pdf))
    stats = scan(doc)
    chapters = propose_chapters(doc, args.toc_level)
    book = build_book(args, doc, stats, chapters)
    book["pdf"] = pdf.name

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    report = make_report(doc, stats, chapters, book)
    print(report)
    print(f"-> book.json: {out}")
    if args.report:
        rp = Path(args.report)
        rp.parent.mkdir(parents=True, exist_ok=True)
        rp.write_text(report, encoding="utf-8")
        print(f"-> report: {rp}")


if __name__ == "__main__":
    main()
