#!/usr/bin/env python3
"""보고서 한 회차를 사이트에 추가한다(파이썬 표준 라이브러리만 사용).

사용법:
  python3 tools/add_issue.py --kind daily  --date 2026-12-14 --html report.html --meta meta.json
  python3 tools/add_issue.py --kind weekly --date 2026-12-19 --html report.html --meta meta.json

- report.html: 완성된 보고서 HTML 한 파일(스타일 포함, 외부 스크립트 없음).
- meta.json: {"summary": ["핵심 1", "핵심 2", "핵심 3"], "items": ["다룬 항목 제목", ...], "tags": ["Ru 배선", ...]}

하는 일:
  1) reports/<kind>-<날짜>.html 로 저장한다(같은 회차가 있으면 덮어쓴다).
     검색엔진 수집 거부 표시와 '모음으로 돌아가기' 링크를 넣는다.
  2) data/issues.json 목록에 그 회차를 넣고 날짜 역순으로 정렬한다.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KINDS = {"daily": ("일간", "반도체 데일리 브리핑"), "weekly": ("주간", "반도체 주간 요약")}
ROBOTS = '<meta name="robots" content="noindex,nofollow">'
BACK = ('<p style="max-width:46rem;margin:0 auto;padding:1rem 1.25rem 0;font-size:.9rem">'
        '<a href="../index.html">← 반도체 브리핑 모음</a></p>')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kind", required=True, choices=sorted(KINDS))
    ap.add_argument("--date", required=True, help="YYYY-MM-DD")
    ap.add_argument("--html", required=True, help="완성된 보고서 HTML 파일")
    ap.add_argument("--meta", required=True, help="요약·항목·태그 JSON 파일")
    args = ap.parse_args()

    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.date):
        sys.exit("날짜는 YYYY-MM-DD 형식이어야 합니다.")
    page = Path(args.html).read_text(encoding="utf-8")
    if "<head>" not in page or not re.search(r"<body[^>]*>", page):
        sys.exit("보고서는 <head>와 <body>가 있는 완성된 HTML이어야 합니다.")
    if re.search(r"<script[^>]+src=", page, re.I):
        sys.exit("보고서에는 외부 스크립트를 넣지 않습니다.")
    meta = json.loads(Path(args.meta).read_text(encoding="utf-8"))
    summary = [str(s).strip() for s in meta.get("summary", []) if str(s).strip()]
    items = [str(s).strip() for s in meta.get("items", []) if str(s).strip()]
    tags = [str(s).strip() for s in meta.get("tags", []) if str(s).strip()]
    if not summary or not items:
        sys.exit("meta.json에 summary와 items가 있어야 합니다.")

    if 'name="robots"' not in page:
        page = page.replace("<head>", "<head>\n" + ROBOTS, 1)
    if BACK not in page:
        page = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + "\n" + BACK, page, count=1)

    label, title_prefix = KINDS[args.kind]
    rel = f"reports/{args.kind}-{args.date}.html"
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")

    index_path = ROOT / "data" / "issues.json"
    data = json.loads(index_path.read_text(encoding="utf-8")) if index_path.exists() else {"issues": []}
    issues = [i for i in data.get("issues", []) if not (i.get("date") == args.date and i.get("kind") == label)]
    issues.append({"date": args.date, "kind": label, "title": f"{title_prefix} {args.date}", "url": rel,
                   "summary": summary, "items": items, "tags": tags})
    # 날짜 역순, 같은 날짜면 주간이 일간보다 위
    issues.sort(key=lambda i: (i["date"], i["kind"] == "주간"), reverse=True)
    index_path.parent.mkdir(parents=True, exist_ok=True)
    index_path.write_text(json.dumps({"issues": issues}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"추가함: {rel} · 전체 {len(issues)}회차")


if __name__ == "__main__":
    main()
