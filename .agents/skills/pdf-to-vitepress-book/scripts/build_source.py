#!/usr/bin/env python3
"""把 book.md + structure.json 还原为分章 Markdown 底稿（源语言）。

用法:
  python build_source.py --book books/<slug>/book.json [--source-dir DIR] [--out-dir DIR]

读: <source_dir>/book.md、<source_dir>/structure.json、<source_dir>/figure_map.json（可选）
写: <out_dir>/<与 docs 相同的相对路径>.md（默认 out_dir = source_dir）

所有书级常量（章节、字体、字号阈值、图注、页眉页脚、页面几何、代码语言）都来自 book.json。
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path

from common import Book

# 各语言的「代码行起始」特征；与 COMMON_STARTERS 一起组成 CODE_START
CODE_START_BY_LANG = {
    "python": [r">>>", r"\.\.\.", r"def\s", r"class\s", r"import\s", r"from\s", r"for\s",
               r"if\s", r"elif\s", r"else\s*:", r"return\s", r"print\s*\(", r"self\.",
               r"assert\s", r"with\s", r"yield\s", r"lambda\s", r"raise\s",
               r"try\s*:", r"except\s"],
    "javascript": [r"function\s", r"const\s", r"let\s", r"var\s", r"class\s", r"import\s",
                   r"export\s", r"return\s", r"if\s*\(", r"for\s*\(", r"while\s*\(",
                   r"console\.", r"async\s", r"await\s"],
    "typescript": [],  # 复用 javascript
    "java": [r"public\s", r"private\s", r"protected\s", r"class\s", r"interface\s",
             r"void\s", r"static\s", r"final\s", r"import\s", r"package\s", r"return\s",
             r"new\s", r"int\s", r"String\s", r"System\."],
    "c": [r"#include", r"#define", r"int\s", r"void\s", r"return\s", r"static\s",
          r"struct\s", r"typedef\s", r"printf\s*\(", r"malloc\s*\("],
    "cpp": [r"#include", r"#define", r"int\s", r"void\s", r"return\s", r"std::",
            r"using\s", r"namespace\s", r"class\s", r"struct\s", r"const\s"],
    "csharp": [r"using\s", r"namespace\s", r"class\s", r"public\s", r"private\s",
               r"static\s", r"void\s", r"string\s", r"int\s", r"Console\."],
    "go": [r"func\s", r"package\s", r"import\s", r"return\s", r"var\s", r"type\s",
           r"struct\s", r"defer\s", r"fmt\."],
    "rust": [r"fn\s", r"let\s", r"mut\s", r"pub\s", r"use\s", r"struct\s", r"impl\s",
             r"match\s", r"println!", r"return\s"],
    "ruby": [r"def\s", r"end\b", r"puts\s", r"require\s", r"class\s", r"module\s"],
    "sql": [r"SELECT\s", r"FROM\s", r"WHERE\s", r"INSERT\s", r"UPDATE\s", r"DELETE\s",
            r"CREATE\s", r"JOIN\s", r"GROUP\s", r"ORDER\s"],
    "shell": [r"#!", r"echo\s", r"export\s", r"if\s", r"fi\b", r"for\s", r"do\b", r"done\b"],
    "r": [r"<-", r"function\s*\(", r"library\s*\(", r"require\s*\("],
    "swift": [r"func\s", r"let\s", r"var\s", r"import\s", r"class\s", r"struct\s", r"guard\s"],
}
CODE_START_BY_LANG["typescript"] = CODE_START_BY_LANG["javascript"]

# 「代码 token」词表（marker 启发式用）
CODE_WORDS_BY_LANG = {
    "python": {"print", "import", "from", "def", "class", "return", "for", "in", "if",
               "elif", "else", "while", "with", "as", "try", "except", "lambda", "yield",
               "assert", "self", "none", "true", "false", "pass", "break", "continue"},
    "javascript": {"function", "const", "let", "var", "return", "import", "export",
                   "class", "new", "this", "null", "undefined", "true", "false",
                   "await", "async", "console"},
    "typescript": set(),
    "java": {"public", "private", "protected", "class", "void", "static", "final",
             "return", "new", "int", "string", "true", "false", "null"},
    "c": {"int", "void", "return", "static", "struct", "typedef", "printf", "null"},
    "cpp": {"int", "void", "return", "static", "struct", "class", "const", "true",
            "false", "nullptr"},
    "csharp": {"using", "namespace", "class", "public", "private", "static", "void",
               "string", "int", "var", "new", "return", "true", "false", "null"},
    "go": {"func", "package", "import", "return", "var", "type", "struct", "nil", "true", "false"},
    "rust": {"fn", "let", "mut", "pub", "use", "struct", "impl", "match", "return",
             "true", "false", "none", "some", "ok", "err"},
    "ruby": {"def", "end", "puts", "require", "class", "module", "return", "true", "false", "nil"},
    "sql": {"select", "from", "where", "insert", "update", "delete", "create", "table",
            "join", "group", "order", "null"},
    "shell": {"echo", "export", "if", "fi", "for", "do", "done", "then", "else"},
    "r": {"function", "library", "require", "true", "false", "null", "na"},
    "swift": {"func", "let", "var", "import", "class", "struct", "return", "true", "false", "nil"},
}
CODE_WORDS_BY_LANG["typescript"] = CODE_WORDS_BY_LANG["javascript"]

COMMON_STARTERS = [r"#", r"\[", r"\{", r"[A-Za-z_][A-Za-z0-9_.]*\s*=\s*"]


def make_code_start(languages):
    if not languages:
        return None
    pats = list(COMMON_STARTERS)
    for lang in languages:
        pats.extend(CODE_START_BY_LANG.get(lang.lower(), []))
    return re.compile("^(?:" + "|".join(pats) + ")")


def make_code_words(languages):
    words = set()
    for lang in languages:
        words |= CODE_WORDS_BY_LANG.get(lang.lower(), set())
    return words


def parse_pages(md_text):
    pages = {}
    for m in re.finditer(r"<!-- Page (\d+) -->\s*\n(.*?)(?=<!-- Page \d+ -->|\Z)", md_text, re.S):
        pages[int(m.group(1))] = m.group(2)
    return pages


def strip_picture_text(md_text):
    """去掉 pymupdf4llm 的 `<!-- Start/End of picture text -->` 图内文字块（可跨页）。"""
    out = []
    in_pic = False
    for line in md_text.split("\n"):
        s = line.strip()
        if "<!-- Start of picture text -->" in s:
            in_pic = True
            s = s.split("<!-- Start of picture text -->", 1)[1].strip()
            if not s:
                continue
        if "<!-- End of picture text -->" in s:
            in_pic = False
            s = s.split("<!-- End of picture text -->", 1)[0].strip()
            if not s:
                continue
            out.append(s)
            continue
        if in_pic and not s.startswith("<!-- Page "):
            continue
        out.append(line)
    return "\n".join(out)


def clean_escapes(s):
    s = re.sub(r"\\([\[\]_])", r"\1", s)
    s = s.replace("\\\\", "\\")
    s = s.replace("\x02", "")
    return s


def norm(s):
    return re.sub(r"\s+", "", s)


def code_size(section, book):
    """该页等宽字体里按字符数最多的字号（用来滤掉等宽字体的行内代码/标注）。"""
    sizes = Counter()
    for b in section.get("blocks", []):
        for r in b.get("runs", []):
            if book.is_mono(r.get("font", "")):
                sizes[round(float(r.get("size_points", 0)), 1)] += len(r.get("text", ""))
    return sizes.most_common(1)[0][0] if sizes else None


def code_lines_from_structure(section, book, size=None):
    """按 y 坐标聚合并按 x 排序，返回 (y, x, raw_text) 列表。

    size: 只保留该字号的等宽 run（None = 不过滤）。
    """
    runs = []
    for b in section.get("blocks", []):
        for r in b.get("runs", []):
            if not book.is_mono(r.get("font", "")):
                continue
            if size is not None and round(float(r.get("size_points", 0)), 1) != size:
                continue
            box = r.get("box", {})
            runs.append((round(box.get("y", 0), 1), round(box.get("x", 0), 1), r.get("text", "")))
    runs.sort(key=lambda t: (t[0], t[1]))
    lines = []
    for y, x, text in runs:
        if lines and abs(lines[-1][0] - y) < 2.2:
            lines[-1][2] += text
            lines[-1][1] = min(lines[-1][1], x)
        else:
            lines.append([y, x, text])
    return [(y, x, t) for y, x, t in lines]


def code_block_from_structure(section, book):
    """从 structure 的等宽字体 runs 直接生成一页的代码块文本（保留缩进）。"""
    size = (book.data.get("fonts") or {}).get("mono_size")
    if size is None:
        size = code_size(section, book)
    lines = code_lines_from_structure(section, book, size)
    lines = [(y, x, t.rstrip()) for y, x, t in lines if t.strip()]
    if not lines:
        return None
    has_text_indent = any(t[:1] in (" ", "\t") for _, _, t in lines)
    base_x = min(x for _, x, _ in lines)
    char_w = book.mono_char_width or 4.6
    out = []
    for y, x, t in lines:
        if has_text_indent:
            out.append(t)
        else:
            indent = max(0, int(round((x - base_x) / char_w)))
            out.append("    " * min(indent, 6) + t.strip())
    return "\n".join(out) if out else None


def noise_lines_from_structure(section, book):
    """返回图内小字标签等噪声文本集合及词集合。"""
    noise_lines = set()
    noise_tokens = set()
    max_size = book.noise_max_size
    for b in section.get("blocks", []):
        if b.get("type") == "table":
            continue
        runs = b.get("runs", [])
        if not runs or not max_size:
            continue
        sizes = [r.get("size_points", 10) for r in runs]
        fonts = [str(r.get("font", "")) for r in runs]
        if all(s <= max_size for s in sizes) and not any(book.is_mono(f) for f in fonts):
            t = b.get("text", "").strip()
            if 0 < len(t) <= 90:
                noise_lines.add(norm(t))
            for r in runs:
                rt = r.get("text", "").strip()
                noise_lines.add(norm(rt))
                for w in re.findall(r"[A-Za-z0-9]+", rt):
                    noise_tokens.add(w.lower())
    return noise_lines, noise_tokens


def is_noise_line(line, noise_lines, noise_tokens):
    n = norm(line)
    if n in noise_lines:
        return True
    words = re.findall(r"[A-Za-z0-9]+", line)
    if len(words) >= 2 and len(words) <= 20:
        hits = sum(1 for w in words if w.lower() in noise_tokens)
        if hits / len(words) >= 0.8 and len(line) < 160:
            return True
    return False


def is_running_header_footer(line, book):
    s = line.strip()
    if not s:
        return True
    if re.fullmatch(r"\d+", s):
        return True
    if re.fullmatch(r"\*\*\d+\*\*", s):  # markdown 加粗的页码行
        return True
    for pat in book.header_footer_patterns:
        try:
            if re.search(pat, s):
                return True
        except re.error:
            continue
    return False


def looks_like_code(line, code_start, code_words):
    s = line.strip()
    if not s or s.startswith("#"):
        return False
    if code_start is None:
        return False
    if code_start.match(s):
        return True
    toks = s.split()
    if len(toks) > 45:
        return False
    markers = sum(1 for t in toks
                  if any(ch in t for ch in "=()[]{}<>")
                  or t.strip(".,:;()").lower() in code_words)
    if len(toks) >= 2 and markers / len(toks) >= 0.45:
        return True
    if s.startswith("[") and s.count(",") >= 2 and len(s) < 300:
        return True
    return False


def plausible_code(code_text, code_words):
    """粗筛：像代码的才保留（滤掉图内标签、行内代码的零碎等宽文本）。"""
    lines = [l.strip() for l in code_text.splitlines() if l.strip()]
    if not lines:
        return False
    if len(lines) >= 3:
        return True
    joined = " ".join(lines)
    if any(ch in joined for ch in "=(){}[]<>:"):
        return True
    for l in lines:
        if len(l) > 4 and re.match(
                r"^(import|from|def|class|return|for|if|elif|else|while|with|try|except|assert|print|raise|yield)\b", l):
            return True
    return False


def code_similarity(line, code_norm):
    """md 行与 structure 代码块的相似度（0~1），用于定位代码在 md 中的位置。"""
    s = norm(line)
    if not code_norm or len(s) < 20:
        return 0.0
    if len(s) > 3 * len(code_norm) + 50:
        return 0.0
    sm = SequenceMatcher(None, s, code_norm, autojunk=False)
    if sm.quick_ratio() < 0.35:
        return 0.0
    return sm.ratio()


def process_page(pno, page_md, section, book, code_start, code_words):
    code_text = code_block_from_structure(section, book) if code_start else None
    if code_text and not plausible_code(code_text, code_words):
        code_text = None
    code_norm = norm(code_text) if code_text else ""
    noise_lines, noise_tokens = noise_lines_from_structure(section, book)
    cleaned = []
    for raw_line in page_md.split("\n"):
        line = clean_escapes(raw_line).strip()
        if not line or is_running_header_footer(line, book):
            continue
        if is_noise_line(line, noise_lines, noise_tokens):
            continue
        if line.startswith(">"):
            continue
        cleaned.append(line)
    used_code = False
    out = []
    for line in cleaned:
        if code_text and code_similarity(line, code_norm) >= 0.35:
            if not used_code:
                out.append("<<<CODE>>>" + code_text)
                used_code = True
            continue
        if line.startswith("#"):
            out.append(line)
            continue
        cap = book.parse_caption(line)
        if cap:
            kind, label, num, rest = cap
            out.append(f"> **{label} {num}**" + (f" {rest}" if rest else ""))
            continue
        if code_start and not used_code and code_text and looks_like_code(line, code_start, code_words):
            out.append("<<<CODE>>>" + code_text)
            used_code = True
            continue
        if code_start and used_code and looks_like_code(line, code_start, code_words):
            continue
        out.append(line)
    if code_text and not used_code:
        out.append("<<<CODE>>>" + code_text)
    return out


def merge_lines(lines, book):
    """合并相邻 <<<CODE>>> 块；合并折行的 # 标题；清理残留。"""
    code_lang = book.code_languages[0] if book.code_languages else ""
    merged = []
    i = 0
    while i < len(lines):
        cur = lines[i]
        if cur.startswith("<<<CODE>>>"):
            block = [cur[len("<<<CODE>>>"):]]
            i += 1
            while i < len(lines) and lines[i].startswith("<<<CODE>>>"):
                block.append(lines[i][len("<<<CODE>>>"):])
                i += 1
            merged.append(f"```{code_lang}\n" + "\n".join(block) + "\n```")
            continue
        if cur.startswith("#"):
            title_parts = [cur]
            i += 1
            while i < len(lines) and lines[i].startswith("#") and len(title_parts) < 4:
                title_parts.append(lines[i])
                i += 1
            # 合并折行的章标题
            if len(title_parts) > 1 and title_parts[0].startswith("# "):
                merged.append("# " + " ".join(re.sub(r"^#+\s*", "", t) for t in title_parts))
            else:
                merged.extend(title_parts)
            continue
        merged.append(cur)
        i += 1
    return merged


def add_images(text, figure_map):
    """按 figure_map（键为 "Figure 1.1" 这类 label+num）在对应图注前插入图片。"""
    if not figure_map:
        return text

    def repl(m):
        key = m.group("key").strip()
        item = figure_map.get(key)
        if item and item.get("path"):
            return f"![{key}]({item['path']})\n\n{m.group(0)}"
        return m.group(0)

    return re.sub(r"^> \*\*(?P<key>[^*\n]+?)\*\*", repl, text, flags=re.M)


def main():
    ap = argparse.ArgumentParser(description="book.md + structure.json → 分章 Markdown 底稿")
    ap.add_argument("--book", required=True, help="book.json 路径或书目录")
    ap.add_argument("--source-dir", help="覆盖 book.json 的 source_dir（读取与默认输出目录）")
    ap.add_argument("--out-dir", help="覆盖输出目录（默认 = source_dir）")
    args = ap.parse_args()

    book = Book(args.book)
    source_dir = Path(args.source_dir).resolve() if args.source_dir else book.source_dir
    out_dir = Path(args.out_dir).resolve() if args.out_dir else source_dir

    md_path = source_dir / "book.md"
    struct_path = source_dir / "structure.json"
    if not md_path.exists() or not struct_path.exists():
        raise SystemExit(f"缺少输入: {md_path} / {struct_path}\n请先运行 extract_pdf.py")

    md_text = md_path.read_text(encoding="utf-8")
    structure = json.loads(struct_path.read_text(encoding="utf-8"))
    pages = parse_pages(strip_picture_text(md_text))
    sections = {s["index"] + 1: s for s in structure["sections"]}

    figure_map = {}
    fmap_path = source_dir / "figure_map.json"
    if fmap_path.exists():
        figure_map = json.loads(fmap_path.read_text(encoding="utf-8"))

    code_start = make_code_start(book.code_languages)
    code_words = make_code_words(book.code_languages)

    for ch in book.chapters():
        slug, start, end = ch["slug"], ch["start"], ch["end"]
        lines = []
        for pno in range(start, end + 1):
            lines.extend(process_page(pno, pages.get(pno, ""), sections.get(pno, {}),
                                      book, code_start, code_words))
        merged = merge_lines(lines, book)
        text = "\n\n".join(merged)
        text = re.sub(r"\n{3,}", "\n\n", text)
        text = add_images(text, figure_map)

        out_path = out_dir / book.chapter_relpath(ch)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text.strip() + "\n", encoding="utf-8")
        code_blocks = text.count("```") // 2
        print(f"{slug:44s} pages {start:3d}-{end:3d}  chars={len(text):7d}  code_blocks={code_blocks}")


if __name__ == "__main__":
    main()
