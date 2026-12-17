"""Zero-dependency offline CLI for draft word/char stats and Markdown TOC generation."""
import argparse
import re
import sys
from pathlib import Path


def analyze_text(text: str, wpm: int = 220) -> dict:
    cleaned = text.replace("\r\n", "\n").strip()
    words = re.findall(r"[A-Za-z0-9가-힣]+(?:['’-][A-Za-z0-9]+)?", cleaned)
    chars_with = len(cleaned)
    chars_no = len(re.sub(r"\s+", "", cleaned))
    read_min = max(1, round(len(words) / max(80, wpm))) if words else 0
    return {
        "words": len(words),
        "chars_with_spaces": chars_with,
        "chars_no_spaces": chars_no,
        "reading_minutes": read_min,
    }


def generate_toc(text: str) -> str:
    lines = ["## Table of Contents"]
    for raw in text.splitlines():
        m = re.match(r"^(#{1,3})\s+(.+)$", raw.strip())
        if m:
            lvl, title = len(m.group(1)), m.group(2).strip()
            slug = re.sub(r"\s+", "-", re.sub(r"[^A-Za-z0-9가-힣\s-]", "", title.lower()).strip()) or "sec"
            lines.append(f"{'  ' * (lvl - 1)}- [{title}](#{slug})")
    return "\n".join(lines) if len(lines) > 1 else ""


def main() -> int:
    p = argparse.ArgumentParser(description="DraftForge CLI: offline word/char stats & Markdown TOC.")
    p.add_argument("file", help="Path to .md or .txt file")
    p.add_argument("--toc", action="store_true", help="Print Markdown Table of Contents")
    p.add_argument("--wpm", type=int, default=220, help="Words per minute for reading time")
    args = p.parse_args()

    path = Path(args.file)
    if not path.is_file():
        print(f"File not found: {path}", file=sys.stderr)
        return 1

    text = path.read_text(encoding="utf-8", errors="replace")
    stats = analyze_text(text, args.wpm)
    print(f"Words: {stats['words']} | Chars: {stats['chars_with_spaces']} (no space: {stats['chars_no_spaces']}) | Read: ~{stats['reading_minutes']}m")
    if args.toc:
        toc = generate_toc(text)
        if toc:
            print("\n" + toc)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
