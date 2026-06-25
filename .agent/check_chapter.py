#!/usr/bin/env python3
"""Lightweight chapter stats and risk scan for the novel project."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


AI_LIKE_PATTERNS = [
    "命运的齿轮",
    "空气中弥漫",
    "她意识到",
    "他意识到",
    "不简单",
    "复杂的情绪",
    "无法言说",
    "内心深处",
    "这一刻",
]


def iter_markdown(paths: list[Path]) -> list[Path]:
    files: list[Path] = []
    for path in paths:
        if path.is_file() and path.suffix.lower() == ".md":
            files.append(path)
        elif path.is_dir():
            files.extend(sorted(path.rglob("*.md")))
    return files


def count_words(text: str) -> int:
    text = re.sub(r"`{3}.*?`{3}", "", text, flags=re.S)
    text = re.sub(r"[#>*_\-\[\]()`|]", "", text)
    cjk = re.findall(r"[\u4e00-\u9fff]", text)
    latin = re.findall(r"[A-Za-z0-9]+", text)
    return len(cjk) + len(latin)


def scan_file(path: Path) -> tuple[int, list[str]]:
    text = path.read_text(encoding="utf-8")
    hits = [pattern for pattern in AI_LIKE_PATTERNS if pattern in text]
    return count_words(text), hits


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="+", help="Markdown file or directory paths")
    parser.add_argument("--stats", action="store_true", help="Print word statistics")
    parser.add_argument("--scan", action="store_true", help="Scan AI-like phrases")
    args = parser.parse_args()

    paths = [Path(p) for p in args.paths]
    missing = [str(path) for path in paths if not path.exists()]
    if missing:
        print("Missing paths:")
        for item in missing:
            print(f"- {item}")
        return 2

    files = iter_markdown(paths)
    if not files:
        print("No markdown files found.")
        return 0

    total = 0
    flagged = 0
    for file_path in files:
        words, hits = scan_file(file_path)
        total += words
        if args.stats or not args.scan:
            print(f"{file_path}: {words} words")
        if args.scan and hits:
            flagged += 1
            print(f"{file_path}: possible AI-like phrases: {', '.join(hits)}")

    print(f"Files: {len(files)}")
    print(f"Total words: {total}")
    if args.scan:
        print(f"Flagged files: {flagged}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

