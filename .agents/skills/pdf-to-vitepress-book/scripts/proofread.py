#!/usr/bin/env python3
"""A/B/C 三层自动化校对：结构硬校验、内容一致性、语言残留。

用法:
  python proofread.py --book books/<slug>/book.json [--docs-dir DIR] [--source-dir DIR]

A 结构：代码围栏闭合、图片链接存在、图注与图片配对
B 内容：$$ 平衡、版面噪声残留（book.json 的 header_footer_patterns 与占位注释）、
        与源语言底稿的代码块数量
C 语言：中文段落中混入的英文虚词（仅 target_lang == "zh" 时启用）
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from common import Book

# 中文句子中不应残留的英文虚词/整句（技术术语与代码除外）
SUSPICIOUS_EN = re.compile(
    r"[\u4e00-\u9fff]\s*(?:\b(?:the|and|with|for|that|this|from|into|which|when|where|are|was|were|has|have|will|can|not|but|its|their|our|you)\b)\s*[\u4e00-\u9fff]"
    r"|\b(?:the|and|with|that|this|which|when|where)\b\s*[\u4e00-\u9fff]{2,}"
)

PLACEHOLDER_PATTERNS = [
    r"<!--\s*Image omitted\s*-->",
    r"<!--\s*[Pp]age\s+\d+\s*-->",
]


def strip_code(text):
    return re.sub(r"```.*?```", "", text, flags=re.S)


def main():
    ap = argparse.ArgumentParser(description="A/B/C 三层自动化校对")
    ap.add_argument("--book", required=True, help="book.json 路径或书目录")
    ap.add_argument("--docs-dir", help="覆盖 book.json 的 docs_dir")
    ap.add_argument("--source-dir", help="覆盖 book.json 的 source_dir（源语言底稿）")
    ap.add_argument("--max-issues", type=int, default=60, help="输出问题条数上限")
    args = ap.parse_args()

    book = Book(args.book)
    docs = Path(args.docs_dir).resolve() if args.docs_dir else book.docs_dir
    en_src = Path(args.source_dir).resolve() if args.source_dir else book.source_dir
    pub = docs / "public"

    issues = []
    stats = {"files": 0, "chars": 0, "code_blocks": 0, "images": 0, "captions": 0}
    target_caption_re = book.target_caption_pattern()
    is_zh = book.target_lang == "zh"
    noise_patterns = list(book.header_footer_patterns) + PLACEHOLDER_PATTERNS

    for ch in book.chapters():
        rel = book.chapter_relpath(ch)
        f = docs / rel
        if not f.exists():
            issues.append(f"[A] 缺文件: {rel}")
            continue
        stats["files"] += 1
        text = f.read_text(encoding="utf-8")
        stats["chars"] += len(text)

        fences = text.count("```")
        stats["code_blocks"] += fences // 2
        if fences % 2:
            issues.append(f"[A] 代码围栏未闭合: {rel}")

        # 图片链接存在性（站内路径；外链跳过）
        imgs = re.findall(r"!\[[^\]]*\]\(([^)\s]+)\)", text)
        stats["images"] += len(imgs)
        for p in imgs:
            if p.startswith(("http://", "https://", "data:")):
                continue
            cand = pub / p.lstrip("/")
            if not cand.exists():
                cand = docs / p.lstrip("/")
            if not cand.exists():
                issues.append(f"[A] 图片不存在: {rel} -> {p}")

        # 图注与图片配对：用 book.json 的 target 前缀词 + number_pattern，按完整图注标签匹配
        if target_caption_re:
            for m in re.finditer(r"^> \*\*(.+?)\*\*", text, re.M):
                label = m.group(1).strip()
                if not target_caption_re.match(label):
                    continue
                stats["captions"] += 1
                if not re.search(rf"!\[[^\]]*{re.escape(label)}", text):
                    issues.append(f"[A] 图注缺少对应图片: {rel} -> {label}")

        prose = strip_code(text)

        # 数学公式定界符平衡
        if prose.count("$$") % 2:
            issues.append(f"[B] $$ 不平衡: {rel}")

        # 残留页眉页脚、占位注释
        for pat in noise_patterns:
            try:
                found = list(re.finditer(pat, prose, re.M))
            except re.error:
                continue
            for m in found:
                issues.append(f"[B] 残留版面噪声: {rel}: {m.group(0)[:60]}")

        # 与源语言底稿的代码块数量对比
        en_dir = en_src
        en_file = en_dir / rel
        if en_file.exists():
            en_text = en_file.read_text(encoding="utf-8")
            en_code = en_text.count("```") // 2
            zh_code = fences // 2
            if zh_code < en_code - 2:
                issues.append(f"[B] 译文缺失代码块: {rel} 源={en_code} 译={zh_code}")

        # C 层：中文段落中混入的英文虚词（排除代码、行内代码、链接、URL）
        if is_zh:
            prose2 = prose
            prose2 = re.sub(r"`[^`]*`", "", prose2)
            prose2 = re.sub(r"https?://\S+", "", prose2)
            for lineno, line in enumerate(prose2.splitlines(), 1):
                m = SUSPICIOUS_EN.search(line)
                if m:
                    issues.append(f"[C] 疑似未译英文: {rel}:{lineno}: {m.group(0)}")

    print("统计:", stats)
    print(f"问题数: {len(issues)}")
    for it in issues[:args.max_issues]:
        print(" ", it)
    if len(issues) > args.max_issues:
        print(f"  ... 另有 {len(issues) - args.max_issues} 条")


if __name__ == "__main__":
    main()
