# 에이전트 지침

## 프로젝트
- 반도체 업계 데일리 브리핑·주간 요약을 모아 두는 공개 정적 사이트(GitHub Pages, 빌드 과정 없음).
- `main`에 푸시하면 사이트에 반영된다. 사용자는 프로그래밍 초보자이므로 변경 내용은 쉬운 한국어로 설명한다.

## 회차 추가(예약 작업이 자동으로 수행)
- 완성된 보고서 HTML 한 파일과 `meta.json`(`summary` 3줄, `items` 다룬 항목 제목 전부, `tags`)을 저장소 밖 임시 폴더에 두고 실행한다.
  - 일간: `python3 tools/add_issue.py --kind daily --date YYYY-MM-DD --html <보고서.html> --meta <meta.json>`
  - 주간: `python3 tools/add_issue.py --kind weekly --date YYYY-MM-DD --html <보고서.html> --meta <meta.json>`
- 도구가 `reports/<kind>-<날짜>.html`을 만들고 `data/issues.json`을 갱신한다. 이 두 곳은 손으로 고치지 않는다. 같은 회차를 다시 실행하면 덮어쓴다.
- 태그는 `data/issues.json`에 이미 있는 표기를 다시 쓴다(예: Ru 배선, BSPDN, 하이브리드 본딩, 수출통제). 화학식은 아래첨자 없이 쓴다.
- 커밋 메시지: `[claude] 일간 YYYY-MM-DD 추가` 또는 `[claude] 주간 YYYY-MM-DD 추가`. 바뀐 파일이 그 회차의 보고서와 `data/issues.json`뿐인지 확인한 뒤 푸시한다.

## 내용 규칙
- 공개 사이트다. 공개된 뉴스·학회·보도자료 요약과 원문 링크만 싣는다. 기사 문장을 그대로 옮기지 않는다.
- 사용자 개인 정보, 소속, 업무 내용, 미공개 자료는 넣지 않는다.
- 모든 페이지에 검색엔진 수집 거부 표시(`<meta name="robots" content="noindex,nofollow">`)를 유지한다. 보고서에는 도구가 자동으로 넣는다.
- 보고서에는 외부 스크립트를 넣지 않는다.
