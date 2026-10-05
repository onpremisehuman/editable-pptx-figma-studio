# 검증된 스타일 레퍼런스 — 맬서스 인구론과 AI (HTML)

2026-10-05 Claude Code가 사용자 원본 슬라이드를 직접 렌더·실측해 같은 내용을 세 스타일로 재현한 HTML. 사용자 평가: "스타일은 잘 뺐다, 내용은 다듬어야 한다". **스타일 기준으로만 쓰고 내용은 예시로 취급한다.**

| 파일 | 스타일 문서 | 원본 |
|---|---|---|
| `gov.html` | `references/government-work-report/DESIGN.md` | 정부 업무보고 아카이브(기획예산처·외교부·교육부 장면군) |
| `humanities.html` | `references/design-library/humanities-editorial/DESIGN.md` | 사용자 인문 세미나 PT 4종 |
| `mine.html` | `references/user-ppt-style.md` | 「전직원 AI 실무활용사례 교육」 최종안 |

- 열기: `index.html`. 덱 안에서 ← → / 스페이스 / 클릭, `?p=N` 특정 장, `?all=1` 전 장 나열, 인쇄 시 1장=1쪽.
- 미리보기: `preview-*.jpg`(재현본만). 원본과 나란히 놓은 비교 이미지는 원본 저작물·실명이 포함되어 이 공개 저장소에 넣지 않았다(작성자 PC의 프로젝트 폴더에만 보관).
- `tools/shoot.cjs`: 전 장 1920×1080 캡처 + 실제로 렌더되지 않고 대체된 글꼴 + 슬라이드 밖 넘침 검사. `PLAYWRIGHT_FROM=<playwright가 설치된 package.json 경로> node tools/shoot.cjs gov humanities mine`.
- `assets/*.jpg`: 생성 분위기 이미지(실제 현장 아님).
- HTML 워크플로의 편집 모드·자동 저장은 아직 넣지 않은 스타일 레퍼런스다.
- 표지의 발표자명은 공개용으로 `발표자`로 바꿨다.
