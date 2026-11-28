# Design Diversity deck packs — 60 slide design contracts with native templates

## Attribution

- Original work: **Design Diversity** — catalog https://design-diversity.vercel.app/ , source https://github.com/epoko77-ai/design-diversity
- Author: Design Diversity contributors (GitHub `epoko77-ai`, profile name Liam lee). Copyright (c) 2026 Design Diversity contributors.
- License: MIT. The upstream license text and its scope note are kept verbatim in [LICENSE](LICENSE). Each pack's own learning sources and font licenses are in its `meta.yaml`; original brand assets, trademarks, and proprietary design systems referenced there stay under their own licenses.
- Imported revision: commit `a9c6336c5a79b404863e7511a9a40e460b793264` (2026-11-28), catalog schema `design-pack-schema v2`, the 60 PPT packs published in `catalog.json` (all `spec_version: v5`, `status: pass`).
- Not imported: the 30 web one-page packs (web page styles, not slide contracts), the 5 unpublished PPT folders, preview/page images, `build.py` generators, and the `design-pick` skill itself. Use the catalog page linked in each row to see the rendered slides.
- What is unchanged: every `DESIGN.md` here is the upstream `prompt.md` body verbatim under a short attribution header; `tokens.json` and `meta.yaml` are byte-for-byte copies. The `template.pptx` files are not committed to this repository: upstream's license note lists the specs, tokens, and documentation but does not name the templates, so they are fetched from the original repository instead of being redistributed here. The grouping and the short `쓰임` labels in the table below were written for this library and are not upstream text.

Keep this attribution and the LICENSE file whenever these files are copied or redistributed. When a deliverable is built from a pack, record the pack slug and the Design Diversity source in the speaker notes or delivery note, the same place other sources go.

## Layout

```text
references/design-library/design-diversity/
  INDEX.md, LICENSE, templates.sha256
  <slug>/DESIGN.md      upstream prompt.md (full spec: grid, color roles, type, slide archetypes, chart rules, prohibitions)
  <slug>/tokens.json    machine-readable tokens
  <slug>/meta.yaml      learning sources, required fonts, scenario, QA status
assets/design-library/design-diversity/
  <slug>/template.pptx  native editable template, about 20 slides (local only, not in git)
  NOTICE.md
```

### Getting the templates

`assets/design-library/design-diversity/*/template.pptx` is ignored by git. On a fresh clone, run:

```powershell
python scripts/fetch_design_diversity_templates.py
```

It downloads each template from `epoko77-ai/design-diversity` at the pinned commit and verifies it against [templates.sha256](templates.sha256). `--check` verifies the local files without using the network. If the templates cannot be fetched, build in mode B from the spec.

## How to use a pack in this skill

1. Finish the story and the wireframe first, as for any other contract. A pack decides visual language, not the information relationship.
2. Pick one pack from the table by audience, evidence type, and density. Use one pack per deck; do not mix a pack with another contract inside one slide.
3. Read that pack's `DESIGN.md` in full. Each spec gives two modes: **A** open `template.pptx`, keep the archetype slides you need, and replace text while preserving run formatting and native chart data; **B** rebuild from the spec when no archetype fits. Prefer mode A.
4. Work on a copy of the template. Never edit the file under `assets/`.
5. Replace every piece of the pack's fictional scenario (names, figures, dates, sources) with the user's real content. Leftover sample text is a delivery defect.
6. Run this skill's normal gates afterwards: render every slide, check Korean text fit, sources, and the editable-layer contract in `references/quality-gates.md`.

## Rules that differ from the rest of this library

- **Fonts.** Packs name their own free fonts (see the list below and each `meta.yaml`), and the template theme is set to them. That is a declared contract font, not a silent fallback, so it is allowed here. Check that every listed font is installed in the active renderer before building; if one is missing, ask the user before installing anything. If the user wants their house families instead, remap the Korean faces deliberately, re-run text fit on every slide, and state the substitution in the delivery note.
- **User style overrides.** `내 스타일`, a user-supplied reference, and the formal [government work report](../../government-work-report/DESIGN.md) set still take priority over any pack. The public-sector packs (`ppt-korea-policy-navy` and the five ministry mirror packs) are options for a presentation-style briefing, not a replacement for the government work report reference set.
- **Mirror packs.** Rows marked `(미러)` reproduce the visual grammar of a real corporate or ministry deck with fictional names. Slugs that contain a company or ministry name identify the grammar that was studied; they are not official systems. Never add the real logo, wordmark, or copied sentences.
- **Color.** A pack's palette is used as specified, including packs built on violet or gradients. The library rule against purple as a generic AI color still applies everywhere else.

## Selector

Axes are the upstream catalog values: `color · type · layout · space`.

### 컨설팅·전략·IR·금융 (15)

| 팩 | slug | 쓰임 | 축 | 장수 | 원본 |
|---|---|---|---|---|---|
| [컨설팅 정밀그리드](ppt-consulting-precision-grid/DESIGN.md) | `ppt-consulting-precision-grid` | 이사회 사전 배포용 전략 보고서 | mono · minimal-sans · strict-grid · dense | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-consulting-precision-grid/) |
| [모노크롬 리스크](ppt-monochrome-risk/DESIGN.md) | `ppt-monochrome-risk` | 금융그룹 리스크위원회 보고 | mono · heavy-display · strict-grid · balanced | 22 | [보기](https://design-diversity.vercel.app/pack/ppt-monochrome-risk/) |
| [스타트업 피치 컬러풀](ppt-startup-pitch-colorful/DESIGN.md) | `ppt-startup-pitch-colorful` | 시리즈 A 투자 피치덱 | vivid-primary · mixed · centered · balanced | 21 | [보기](https://design-diversity.vercel.app/pack/ppt-startup-pitch-colorful/) |
| [Precision Fintech Deck](ppt-precision-fintech-deck/DESIGN.md) | `ppt-precision-fintech-deck` | 결제·송금 인프라 분기 실적·제품 업데이트 | pastel · minimal-sans · asymmetric · airy | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-precision-fintech-deck/) |
| [Monochrome Infrastructure Deck](ppt-monochrome-infrastructure-deck/DESIGN.md) | `ppt-monochrome-infrastructure-deck` | 인프라 펀드 투자자 총회 | mono · mixed · strict-grid · balanced | 21 | [보기](https://design-diversity.vercel.app/pack/ppt-monochrome-infrastructure-deck/) |
| [Strategy Navy Deck](ppt-strategy-navy-deck/DESIGN.md) | `ppt-strategy-navy-deck` | 지주사 이사회 중장기 전략 보고 | vivid-primary · mixed · strict-grid · dense | 21 | [보기](https://design-diversity.vercel.app/pack/ppt-strategy-navy-deck/) |
| [MBB Ghost Deck Framework](ppt-mckinsey-ghost-deck/DESIGN.md) | `ppt-mckinsey-ghost-deck` | 가설과 스토리라인을 먼저 세우는 문제 해결 덱 | mono · minimal-sans · asymmetric · balanced | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-mckinsey-ghost-deck/) |
| [BCG 익스히빗 덱](ppt-bcg-exhibit-deck/DESIGN.md) | `ppt-bcg-exhibit-deck` | 증거 번호를 단 근거 중심 전략 덱 | vivid-primary · minimal-sans · strict-grid · balanced | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-bcg-exhibit-deck/) |
| [베인 리절츠 덱](ppt-bain-results-deck/DESIGN.md) | `ppt-bain-results-deck` | 결과 수치를 앞세운 성과 보고 | vivid-primary · minimal-sans · centered · balanced | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-bain-results-deck/) |
| [골드만 IR 덱](ppt-goldman-ir-deck/DESIGN.md) | `ppt-goldman-ir-deck` | IPO 로드쇼·피치북 | dark · serif-editorial · strict-grid · balanced | 22 | [보기](https://design-diversity.vercel.app/pack/ppt-goldman-ir-deck/) |
| [삼성전자 IR 절제](ppt-samsung-ir-restrained/DESIGN.md) | `ppt-samsung-ir-restrained` | 대기업 분기 IR 컨퍼런스 콜 (미러) | vivid-primary · minimal-sans · asymmetric-content-driven · balanced | 18 | [보기](https://design-diversity.vercel.app/pack/ppt-samsung-ir-restrained/) |
| [SKT 인터랙티브 AI 피라미드](ppt-skt-interactive-ai-pyramid/DESIGN.md) | `ppt-skt-interactive-ai-pyramid` | 통신사 AI 연차보고서 (미러) | monochrome-blue · thin-display · asymmetric-content-driven · balanced-with-whitespace | 21 | [보기](https://design-diversity.vercel.app/pack/ppt-skt-interactive-ai-pyramid/) |
| [현대차 시네마틱 인베스터데이](ppt-hyundai-cinematic-investor-day/DESIGN.md) | `ppt-hyundai-cinematic-investor-day` | CEO 인베스터 데이 IR 키노트 (미러) | dark · heavy-display · full-bleed · balanced | 19 | [보기](https://design-diversity.vercel.app/pack/ppt-hyundai-cinematic-investor-day/) |
| [네이버 통합보고서 어워드](ppt-naver-integrated-report-award/DESIGN.md) | `ppt-naver-integrated-report-award` | IT 플랫폼 통합보고서(ESG·지속가능경영) (미러) | multi-segment-signature · giant-display-sans · data-card-grid · dual-mode-breath | 18 | [보기](https://design-diversity.vercel.app/pack/ppt-naver-integrated-report-award/) |
| [카카오 1Q26 보수 IR](ppt-kakao-friendly-card-news/DESIGN.md) | `ppt-kakao-friendly-card-news` | 플랫폼 기업 분기 실적발표 (미러) | accent-signal · humanist-sans · strict-grid · balanced | 18 | [보기](https://design-diversity.vercel.app/pack/ppt-kakao-friendly-card-news/) |

### 공공·정책·기관 보고 (8)

| 팩 | slug | 쓰임 | 축 | 장수 | 원본 |
|---|---|---|---|---|---|
| [한국 정책보고서 네이비](ppt-korea-policy-navy/DESIGN.md) | `ppt-korea-policy-navy` | 정부·공공기관 정책 추진계획 브리핑 | dark · minimal-sans · strict-grid · balanced | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-korea-policy-navy/) |
| [Bold Block Infographic Deck](ppt-bold-block-infographic-deck/DESIGN.md) | `ppt-bold-block-infographic-deck` | 공공기관·재단 연차 임팩트 리포트 | vivid-primary · heavy-display · block-grid · dense | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-bold-block-infographic-deck/) |
| [Archival Index Deck](ppt-archival-index-deck/DESIGN.md) | `ppt-archival-index-deck` | 기록원 디지털화 사업 보고 | mono · mixed · strict-grid · dense | 21 | [보기](https://design-diversity.vercel.app/pack/ppt-archival-index-deck/) |
| [산업통상부 슬로건 캘리그래피](ppt-motie-slogan-infographic/DESIGN.md) | `ppt-motie-slogan-infographic` | 부처 업무보고(한 줄 슬로건 중심) (미러) | navy-mono-with-gold-cyan-accent · slogan-calligraphy-driven · asymmetric-card-grid + photo-fullscreen + map-pin-infographic · generous-breathing-slogan-dominant | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-motie-slogan-infographic/) |
| [과기정통부 정통 정부 라이트](ppt-msit-ai-three-powers/DESIGN.md) | `ppt-msit-ai-three-powers` | 과학기술 부처 업무계획 발표 (미러) | light-navy-pale-blue · pretendard-balanced · asymmetric-2col-with-ribbon · balanced | 19 | [보기](https://design-diversity.vercel.app/pack/ppt-msit-ai-three-powers/) |
| [기획재정부 시네마틱 브리핑](ppt-moef-fiscal-blue/DESIGN.md) | `ppt-moef-fiscal-blue` | 재정·경제 부처 합동 업무보고 (미러) | multi · mixed · hybrid · medium | 19 | [보기](https://design-diversity.vercel.app/pack/ppt-moef-fiscal-blue/) |
| [문체부 K-컬처 라벤더](ppt-mcst-k-culture/DESIGN.md) | `ppt-mcst-k-culture` | 문화 부처 업무보고 (미러) | pastel-accent · mixed · hybrid · medium | 19 | [보기](https://design-diversity.vercel.app/pack/ppt-mcst-k-culture/) |
| [통일부 한반도 평화공존](ppt-unikorea-peace-coexistence/DESIGN.md) | `ppt-unikorea-peace-coexistence` | 외교·통일 부처 업무계획 보고 (미러) | dark · mixed · strict-grid · balanced | 18 | [보기](https://design-diversity.vercel.app/pack/ppt-unikorea-peace-coexistence/) |

### 키노트·제품 발표 (13)

| 팩 | slug | 쓰임 | 축 | 장수 | 원본 |
|---|---|---|---|---|---|
| [Keynote 미니멀 풀블리드](ppt-keynote-minimal-fullbleed/DESIGN.md) | `ppt-keynote-minimal-fullbleed` | 제품 런칭 키노트 | mono · minimal-sans · full-bleed · airy | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-keynote-minimal-fullbleed/) |
| [글래스모피즘](ppt-glassmorphism/DESIGN.md) | `ppt-glassmorphism` | 소비자 디바이스 제품 비전 발표 | gradient · minimal-sans · centered · airy | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-glassmorphism/) |
| [비비드 그라디언트 퓨처](ppt-vivid-gradient-future/DESIGN.md) | `ppt-vivid-gradient-future` | AI·바이오 스타트업 미래 비전·기술 로드맵 | gradient · heavy-display · full-bleed · balanced | 18 | [보기](https://design-diversity.vercel.app/pack/ppt-vivid-gradient-future/) |
| [익스프레시브 머티리얼](ppt-expressive-material/DESIGN.md) | `ppt-expressive-material` | 디자인 시스템 런칭 발표 | vivid-primary · mixed · block-grid · balanced | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-expressive-material/) |
| [Editorial Product Deck](ppt-editorial-product-deck/DESIGN.md) | `ppt-editorial-product-deck` | 단일 제품 런칭 브리핑 | earth · serif-editorial · strict-grid · balanced | 21 | [보기](https://design-diversity.vercel.app/pack/ppt-editorial-product-deck/) |
| [Cinematic Keynote Deck](ppt-cinematic-keynote-deck/DESIGN.md) | `ppt-cinematic-keynote-deck` | 영화 문법의 비전 키노트 | dark · minimal-sans · full-bleed · balanced | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-cinematic-keynote-deck/) |
| [Every 골든 그리드 키노트](ppt-every-golden-grid-keynote/DESIGN.md) | `ppt-every-golden-grid-keynote` | 브랜드 리뉴얼 제안 키노트(황금비 레이아웃) | mono · minimal-sans · block-grid · balanced | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-every-golden-grid-keynote/) |
| [Pattern 볼드 포스터 키노트](ppt-pattern-bold-poster-keynote/DESIGN.md) | `ppt-pattern-bold-poster-keynote` | 스포츠·스트리트 브랜드 시즌 런칭 | vivid-primary · heavy-display · full-bleed · airy | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-pattern-bold-poster-keynote/) |
| [Altezza 울트라모던 키노트](ppt-altezza-ultramodern-keynote/DESIGN.md) | `ppt-altezza-ultramodern-keynote` | 제품·공간 런칭 키노트 | dark · heavy-display · asymmetric · dense | 19 | [보기](https://design-diversity.vercel.app/pack/ppt-altezza-ultramodern-keynote/) |
| [Kula 미니멀리스트 키노트](ppt-kula-minimalist-keynote/DESIGN.md) | `ppt-kula-minimalist-keynote` | 웰니스 브랜드 소개·시리즈 A | earth · minimal-sans · block-grid · airy | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-kula-minimalist-keynote/) |
| [Epoch 프리미엄 키노트](ppt-epoch-premium-keynote/DESIGN.md) | `ppt-epoch-premium-keynote` | 창립 기념·장기 비전 연대기 | dark · mixed · centered · balanced | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-epoch-premium-keynote/) |
| [Folio 포트폴리오 키노트](ppt-folio-portfolio-keynote/DESIGN.md) | `ppt-folio-portfolio-keynote` | 스튜디오 포트폴리오·크리덴셜 | vivid-primary · minimal-sans · asymmetric · balanced | 21 | [보기](https://design-diversity.vercel.app/pack/ppt-folio-portfolio-keynote/) |
| [다크 럭셔리 키노트](ppt-dark-luxury-keynote/DESIGN.md) | `ppt-dark-luxury-keynote` | 하이엔드 브랜드 VIP 언베일링 | dark · serif-editorial · full-bleed · airy | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-dark-luxury-keynote/) |

### 테크·엔지니어링·다이어그램 (7)

| 팩 | slug | 쓰임 | 축 | 장수 | 원본 |
|---|---|---|---|---|---|
| [다크모드 테크](ppt-dark-tech/DESIGN.md) | `ppt-dark-tech` | AI 인프라·개발자 플랫폼 기술 발표 | dark · mono · asymmetric · balanced | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-dark-tech/) |
| [미니멀 모노 노트](ppt-minimal-mono-note/DESIGN.md) | `ppt-minimal-mono-note` | RFC 문서 형식의 기술 제안 | mono · mono · centered · airy | 21 | [보기](https://design-diversity.vercel.app/pack/ppt-minimal-mono-note/) |
| [Engineered Dark Deck](ppt-engineered-dark-deck/DESIGN.md) | `ppt-engineered-dark-deck` | 하드웨어 엔지니어링 리뷰 | dark · minimal-sans · centered · airy | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-engineered-dark-deck/) |
| [Isometric Platform Deck](ppt-isometric-platform-deck/DESIGN.md) | `ppt-isometric-platform-deck` | B2B 플랫폼 아키텍처·고객 제안서 | mono · minimal-sans · centered · airy | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-isometric-platform-deck/) |
| [Blueprint Schematic Deck](ppt-blueprint-schematic-deck/DESIGN.md) | `ppt-blueprint-schematic-deck` | 도시·건축 설계 제안서 | dark · mono · strict-grid · dense | 19 | [보기](https://design-diversity.vercel.app/pack/ppt-blueprint-schematic-deck/) |
| [Prismatic Dark Diagram Deck](ppt-prismatic-dark-deck/DESIGN.md) | `ppt-prismatic-dark-deck` | 광학·딥테크 기술 쇼케이스 겸 투자 덱 | gradient · minimal-sans · full-bleed · balanced | 19 | [보기](https://design-diversity.vercel.app/pack/ppt-prismatic-dark-deck/) |
| [Warm Minimal Diagram Deck](ppt-warm-minimal-diagram-deck/DESIGN.md) | `ppt-warm-minimal-diagram-deck` | 조직 진단·변화 관리 제안서 | earth · minimal-sans · centered · airy | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-warm-minimal-diagram-deck/) |

### 데이터·인포그래픽·리포트 (7)

| 팩 | slug | 쓰임 | 축 | 장수 | 원본 |
|---|---|---|---|---|---|
| [핸드드로운 스케치](ppt-hand-drawn-sketch/DESIGN.md) | `ppt-hand-drawn-sketch` | 워크숍 플레이북·서비스 디자인 리서치 공유 | earth · mixed · asymmetric · balanced | 21 | [보기](https://design-diversity.vercel.app/pack/ppt-hand-drawn-sketch/) |
| [데이터 인포그래픽 헤비](ppt-data-infographic-heavy/DESIGN.md) | `ppt-data-infographic-heavy` | 리서치 기관 산업 리포트 | vivid-primary · minimal-sans · block-grid · dense | 21 | [보기](https://design-diversity.vercel.app/pack/ppt-data-infographic-heavy/) |
| [보태니컬 오가닉](ppt-botanical-organic/DESIGN.md) | `ppt-botanical-organic` | 친환경 브랜드 ESG 보고서 겸 브랜드 소개 | earth · serif-editorial · asymmetric · airy | 21 | [보기](https://design-diversity.vercel.app/pack/ppt-botanical-organic/) |
| [Expressive Soundwave Deck](ppt-expressive-soundwave-deck/DESIGN.md) | `ppt-expressive-soundwave-deck` | 음악·오디오 기업 연간 리포트 | gradient · heavy-display · block-grid · balanced | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-expressive-soundwave-deck/) |
| [Editorial Infographic Deck](ppt-editorial-infographic-deck/DESIGN.md) | `ppt-editorial-infographic-deck` | 시사주간지·싱크탱크 그래픽 리포트 | vivid-primary · serif-editorial · block-grid · balanced | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-editorial-infographic-deck/) |
| [Vivid Gradient Infographic Deck](ppt-vivid-gradient-infographic-deck/DESIGN.md) | `ppt-vivid-gradient-infographic-deck` | 연간 트렌드 리포트 | gradient · heavy-display · block-grid · balanced | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-vivid-gradient-infographic-deck/) |
| [Soft Pastel System Deck](ppt-soft-pastel-system-deck/DESIGN.md) | `ppt-soft-pastel-system-deck` | 헬스케어·육아 앱 사용자 리서치 보고 | pastel · minimal-sans · centered · balanced | 21 | [보기](https://design-diversity.vercel.app/pack/ppt-soft-pastel-system-deck/) |

### 에디토리얼·브랜드 (6)

| 팩 | slug | 쓰임 | 축 | 장수 | 원본 |
|---|---|---|---|---|---|
| [에디토리얼 매거진](ppt-editorial-magazine/DESIGN.md) | `ppt-editorial-magazine` | 라이프스타일 브랜드 연간 매거진 | mono · serif-editorial · asymmetric · balanced | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-editorial-magazine/) |
| [프린트-퍼스트 뉴스페이퍼](ppt-print-first-newspaper/DESIGN.md) | `ppt-print-first-newspaper` | 신문 지면 형식의 탐사보도 특별판 | mono · serif-editorial · block-grid · dense | 21 | [보기](https://design-diversity.vercel.app/pack/ppt-print-first-newspaper/) |
| [럭셔리 에디토리얼 세리프](ppt-luxury-editorial-serif/DESIGN.md) | `ppt-luxury-editorial-serif` | 하이엔드 컬렉션 브랜드 북 | mono · serif-editorial · centered · airy | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-luxury-editorial-serif/) |
| [Warm Hospitality Deck](ppt-warm-hospitality-deck/DESIGN.md) | `ppt-warm-hospitality-deck` | 부티크 리조트 개관·투자 제안서 | earth · minimal-sans · full-bleed · airy | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-warm-hospitality-deck/) |
| [Confident Color-Block Deck](ppt-confident-color-block-deck/DESIGN.md) | `ppt-confident-color-block-deck` | 브랜드 전략·캠페인 플랜 | vivid-primary · heavy-display · asymmetric · airy | 21 | [보기](https://design-diversity.vercel.app/pack/ppt-confident-color-block-deck/) |
| [Heritage Luxury Deck](ppt-heritage-luxury-deck/DESIGN.md) | `ppt-heritage-luxury-deck` | 헤리티지 아카이브 겸 파트너 프레젠테이션 | earth · serif-editorial · centered · balanced | 20 | [보기](https://design-diversity.vercel.app/pack/ppt-heritage-luxury-deck/) |

### 포스터·레트로·조형 (4)

| 팩 | slug | 쓰임 | 축 | 장수 | 원본 |
|---|---|---|---|---|---|
| [네오브루탈리즘](ppt-neo-brutalism/DESIGN.md) | `ppt-neo-brutalism` | 크리에이티브 에이전시 캠페인 제안서 | vivid-primary · heavy-display · block-grid · dense | 21 | [보기](https://design-diversity.vercel.app/pack/ppt-neo-brutalism/) |
| [90s 멤피스 레트로](ppt-memphis-retro-90s/DESIGN.md) | `ppt-memphis-retro-90s` | 팝업 페스티벌·컬처 브랜드 시즌 런칭 | vivid-primary · heavy-display · asymmetric · dense | 19 | [보기](https://design-diversity.vercel.app/pack/ppt-memphis-retro-90s/) |
| [스위스 에디토리얼 볼드](ppt-swiss-editorial-bold/DESIGN.md) | `ppt-swiss-editorial-bold` | 디자인 컨퍼런스 기조·리서치 발표 | vivid-primary · heavy-display · strict-grid · balanced | 21 | [보기](https://design-diversity.vercel.app/pack/ppt-swiss-editorial-bold/) |
| [바우하우스 지오메트릭](ppt-bauhaus-geometric/DESIGN.md) | `ppt-bauhaus-geometric` | 건축·디자인 학교 전시 기획안 | vivid-primary · heavy-display · asymmetric · balanced | 21 | [보기](https://design-diversity.vercel.app/pack/ppt-bauhaus-geometric/) |

## Fonts named by the packs

All are listed upstream as free licenses (mostly OFL-1.1); confirm in each `meta.yaml`. Font binaries are not included.

| 폰트 | 쓰는 팩 수 |
|---|---|
| Pretendard | 45 |
| Noto Serif KR | 12 |
| Geist Mono | 9 |
| IBM Plex Mono | 9 |
| Archivo | 7 |
| Source Serif 4 | 5 |
| Poppins | 4 |
| Playfair Display | 3 |
| Anton | 2 |
| Geist | 2 |
| Georgia | 2 |
| Nanum Pen | 2 |
| Spectral | 2 |
| Archivo Black | 1 |
| Arial | 1 |
| Bodoni Moda | 1 |
| Cormorant Garamond | 1 |
| IBM Plex Sans | 1 |
| Manrope | 1 |
| Montserrat | 1 |
| Nunito Sans | 1 |
| PT Serif | 1 |
| Quicksand | 1 |
| Work Sans | 1 |

### Names the official fonts answer to

The templates also use three families that no `meta.yaml` lists: Plus Jakarta Sans, Hanken Grotesk, and Newsreader (all on Google Fonts, OFL).

The templates name weights as separate families (`Pretendard SemiBold`, `Archivo ExtraBold`, `Poppins Bold`), which is how the official static files register on Windows. Four names are different: the pack author built the templates with fonts renamed by their own pipeline, and the official files register under other names. Before rendering or delivering a deck built from one of these templates, run the copy through `scripts/remap_typefaces.py`, which rewrites only the typeface names:

| Name in the template | Official font name | Packs |
|---|---|---|
| `Nanum Pen` | `Nanum Pen Script` (나눔손글씨 펜) | `ppt-hand-drawn-sketch`, `ppt-editorial-magazine`, `ppt-unikorea-peace-coexistence` |
| `Bodoni Moda` | `Bodoni Moda 11pt` | `ppt-luxury-editorial-serif` |
| `Nunito Sans` | `Nunito Sans Normal` | `ppt-soft-pastel-system-deck` |
| `Nunito Sans SemiBold` | `Nunito Sans Normal SemiBold` | `ppt-soft-pastel-system-deck` |

```powershell
python scripts/remap_typefaces.py "assets/design-library/design-diversity/<slug>/template.pptx" "<project>/working.pptx"
```

Do not install renamed or re-instanced copies of these fonts to make the template names resolve. The files under `assets/` stay byte-identical to upstream; the rename happens in the working copy.

Where to get the fonts: Pretendard from `orioncactus/pretendard` (static TTF), every other family from Google Fonts (static files; Bodoni Moda, Nunito Sans, and Newsreader only ship as variable fonts with usable names). Noto Serif KR needs the ExtraBold weight, which an older variable install does not expose.
