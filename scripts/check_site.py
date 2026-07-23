#!/usr/bin/env python3
"""Static integrity checks for the Japanese study site."""
from html.parser import HTMLParser
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"


class SiteParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.duplicates = set()
        self.tags = set()
        self.viewport = False

    def handle_starttag(self, tag, attrs):
        self.tags.add(tag)
        attributes = dict(attrs)
        if tag == "meta" and attributes.get("name") == "viewport":
            self.viewport = True
        element_id = attributes.get("id")
        if element_id:
            if element_id in self.ids:
                self.duplicates.add(element_id)
            self.ids.add(element_id)


def main():
    errors = []
    if not INDEX.exists():
        print("FAIL: index.html 파일이 없습니다.")
        return 1
    raw = INDEX.read_text(encoding="utf-8")
    parser = SiteParser()
    parser.feed(raw)
    for tag in ("html", "head", "body", "title", "canvas"):
        if tag not in parser.tags:
            errors.append(f"필수 태그 누락: {tag}")
    if not parser.viewport:
        errors.append("viewport 메타 태그 누락")
    if parser.duplicates:
        errors.append("중복 id: " + ", ".join(sorted(parser.duplicates)))
    if not re.search(r"charset\s*=\s*[\"']?utf-8", raw, re.I):
        errors.append("UTF-8 charset 선언 누락")
    for term in ("히라가나", "가타카나", "탁음", "반탁음", "콤보", "조사", "단어", "문장", "한자", "localStorage", "pointerdown", "touchstart"):
        if term not in raw:
            errors.append(f"필수 학습 데이터 또는 기능 누락: {term}")
    if errors:
        print("FAIL")
        for error in errors:
            print("-", error)
        return 1
    print("PASS: 정적 사이트 무결성 검사를 통과했습니다.")
    print(f"- 파일 크기: {INDEX.stat().st_size:,} bytes")
    print(f"- 고유 id 수: {len(parser.ids)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
