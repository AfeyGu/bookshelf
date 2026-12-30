#!/usr/bin/env python3
"""pdf-to-vitepress-book 公共工具：book.json 读取、路径与图注/字体约定。

所有脚本都用 `--book <book.json 或书目录>` 指定书；书级配置见 SKILL.md 的 book.json 说明。
"""
from __future__ import annotations

import json
import re
from pathlib import Path

DEFAULT_DOCS_DIR = "docs"
DEFAULT_SOURCE_DIR = "docs-source"

# 译文里图/表编号前缀的默认映射；可在 book.json 用 captions_target 覆盖
DEFAULT_TARGET_CAPTIONS = {
    "zh": {"figure": ["图"], "table": ["表"]},
    "en": {"figure": ["Figure"], "table": ["Table"]},
}


def find_book_file(arg):
    """arg 可以是 book.json 的路径，也可以是含 book.json 的书目录。"""
    p = Path(arg)
    if p.is_dir():
        p = p / "book.json"
    p = p.resolve()
    if not p.is_file():
        raise SystemExit(f"找不到 book.json: {p}")
    return p


class Book:
    """一本书的 book.json 配置（见 SKILL.md）。相对路径都相对 book.json 所在目录。"""

    def __init__(self, book_json):
        self.path = find_book_file(book_json)
        self.dir = self.path.parent
        self.data = json.loads(self.path.read_text(encoding="utf-8"))
        self.slug = self.data.get("slug") or self.dir.name

    # ---------- 路径 ----------
    @property
    def docs_dir(self) -> Path:
        return (self.dir / (self.data.get("docs_dir") or DEFAULT_DOCS_DIR)).resolve()

    @property
    def source_dir(self) -> Path:
        return (self.dir / (self.data.get("source_dir") or DEFAULT_SOURCE_DIR)).resolve()

    @property
    def pdf_path(self) -> Path:
        pdf = self.data.get("pdf")
        if not pdf:
            raise SystemExit(f"{self.path}: 缺少 pdf 字段")
        return (self.dir / pdf).resolve()

    # ---------- 章节 ----------
    def chapters(self):
        return self.data.get("chapters") or []

    def chapter_relpath(self, ch) -> Path:
        """章节 md 相对 docs（也相对 docs-source）根目录的路径。"""
        kind = ch.get("kind", "chapter")
        slug = ch["slug"]
        if kind == "front":
            return Path(f"{slug}.md")
        if kind == "appendix":
            return Path("appendices") / f"{slug}.md"
        return Path("chapters") / f"{slug}.md"

    def chapter_figure_dir(self, ch):
        """插图子目录（docs/public/figures/<dir>）；卷首章返回 None。"""
        if ch.get("figure_dir"):
            return ch["figure_dir"]
        kind = ch.get("kind", "chapter")
        slug = ch.get("slug", "")
        if kind == "chapter":
            m = re.match(r"(\d+)", slug)
            if m:
                return f"ch{int(m.group(1)):02d}"
        if kind == "appendix":
            m = re.match(r"([A-Za-z])", slug)
            if m:
                return f"app{m.group(1).lower()}"
        return None

    # ---------- 图注 ----------
    def caption_pattern(self):
        cap = self.data.get("captions") or {}
        words = list(cap.get("figure") or []) + list(cap.get("table") or [])
        if not words:
            return None
        num = cap.get("number_pattern") or r"\d+(?:\.\d+)?"
        alt = "|".join(sorted((re.escape(w) for w in words), key=len, reverse=True))
        return re.compile(rf"^(?P<label>{alt})\s+(?P<num>{num})(?!\d)")

    def parse_caption(self, line):
        """返回 (kind, label, num, rest) 或 None；kind 为 figure/table。

        captions.skip_lowercase_rest（默认 true）：图号后紧跟小写开头的句子
        （如「Figure 3.7 shows ...」）是正文引用，不算图注。
        """
        pat = self.caption_pattern()
        if not pat:
            return None
        m = pat.match(line)
        if not m:
            return None
        label, num = m.group("label"), m.group("num")
        cap = self.data.get("captions") or {}
        kind = "table" if label in (cap.get("table") or []) else "figure"
        rest = line[m.end():].strip()
        if cap.get("skip_lowercase_rest", True) and rest and rest[0].islower():
            return None
        return kind, label, num, rest

    def target_caption_pattern(self):
        """译文图注的编号规则：target 前缀词 + 与源语言相同的 number_pattern。"""
        words = []
        for kind in ("figure", "table"):
            words += self.target_caption_words(kind)
        if not words:
            return None
        num = (self.data.get("captions") or {}).get("number_pattern") or r"\d+(?:\.\d+)?"
        alt = "|".join(sorted((re.escape(w) for w in words), key=len, reverse=True))
        return re.compile(rf"^(?P<label>{alt})\s+(?P<num>{num})(?!\d)")

    def target_caption_words(self, kind):
        """译文里图/表编号的前缀词（校对用）。"""
        tgt = self.data.get("captions_target")
        if tgt and tgt.get(kind):
            return list(tgt[kind])
        lang = self.data.get("target_lang") or "zh"
        return DEFAULT_TARGET_CAPTIONS.get(lang, {}).get(kind, [])

    # ---------- 字体 ----------
    def is_mono(self, font):
        for m in (self.data.get("fonts") or {}).get("mono") or []:
            if m and m.lower() in str(font).lower():
                return True
        return False

    def is_body(self, font, size):
        f = self.data.get("fonts") or {}
        if size < f.get("body_min_size", 0):
            return False
        return any(m and m.lower() in str(font).lower() for m in f.get("body") or [])

    @property
    def noise_max_size(self):
        return (self.data.get("fonts") or {}).get("noise_max_size", 0)

    @property
    def mono_char_width(self):
        return (self.data.get("page") or {}).get("mono_char_width", 4.6)

    @property
    def code_languages(self):
        return (self.data.get("code") or {}).get("languages") or []

    @property
    def page(self):
        return self.data.get("page") or {}

    @property
    def header_footer_patterns(self):
        return self.data.get("header_footer_patterns") or []

    # ---------- 其它 ----------
    @property
    def target_lang(self):
        return self.data.get("target_lang") or "zh"

    @property
    def translate(self):
        return self.data.get("translate", True)

    def glossary_path(self):
        g = self.data.get("glossary")
        if not g:
            return None
        return (self.dir / g).resolve()
