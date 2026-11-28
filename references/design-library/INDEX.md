# Slide DESIGN.md library

This index turns selected public `getdesign.md` design analyses into independent 16:9 slide design contracts. Use it to choose visual language after the story and information relationship are fixed. These are educational adaptations, not official brand systems; never copy logos, trademarked furniture, proprietary illustrations, or a source composition pixel for pixel.

## Selection order

1. Preserve the approved wireframe and its content slots.
2. Classify the slide's information relationship with [slide-layout-library.md](../slide-layout-library.md).
3. Choose one style contract below from audience, message, evidence, and density.
4. Apply tokens, typography, surface treatment, and prohibitions without changing the wireframe's meaning.
5. Name the chosen `layout family / variation / style contract` in the working plan.

A user-supplied `DESIGN.md`, screenshot, brand guide, or named house style overrides this library. For `내 스타일`, use [user-ppt-style.md](../user-ppt-style.md). For formal government work reports, first use [government-work-report/DESIGN.md](../government-work-report/DESIGN.md) to select the correct scene family; this library may contribute a surface treatment only when it does not conflict with the chosen government reference set.

## Fast selector

| Contract | Best audience | Strongest scene | Density | Evidence | Avoid when |
|---|---|---|---|---|---|
| [IBM enterprise grid](ibm-enterprise/DESIGN.md) | 기관장, 의사결정자 | 거버넌스·매트릭스·KPI | high | 표, 차트, 역할 구조 | 감성·캠페인 중심 |
| [WIRED dense editorial](wired-editorial/DESIGN.md) | 정책·연구 독자 | 진단·근거 묶음·이슈 브리프 | high | 기사, 인용, 연구, 복합 근거 | 단순 절차 설명 |
| [Apple cinematic minimal](apple-cinematic/DESIGN.md) | 대외 발표·비전 공유 | 선언·리빌·결과 | low | 사진, 생성 비주얼, 화면 | 정보량 많은 보고 |
| [Together technical blueprint](together-technical/DESIGN.md) | 기술+기관 의사결정자 | 아키텍처·보안 경계·흐름 | medium-high | 구조도, 로그, 화면 | 비기술적 복지 설명 |
| [Wise public-service green](wise-public-service/DESIGN.md) | 시민·참여자·실무자 | 혜택·여정·참여 안내 | medium | 숫자, 사진, 폼, 지도 | 엄정한 법무·감사 보고 |
| [Claude warm explainer](claude-warm-explainer/DESIGN.md) | 비전문가·교육 대상 | 질문·비유·사람+시스템 | medium-low | 예시, 대화, 실제 화면 | 긴급·성과 압박 장면 |
| [AI Visual How-to](ai-visual-howto/DESIGN.md) | AI 교육·실습 대상 | 화면 안내·프롬프트 실습·결과 검토 | medium | 실제 화면, 확대 크롭, 검색·생성 이미지 | KPI·아키텍처 중심 보고 |
| [HP corporate motion](hp-corporate-motion/DESIGN.md) | 조직·사업 파트너 | 추진축·전환·출범 | medium | 사진, KPI, 화면 | 차분한 연구·법률 문서 |
| [NVIDIA performance technical](nvidia-performance/DESIGN.md) | 기술 책임자·투자 판단 | 벤치마크·역량 스택 | high | 차트, 시스템, 하드웨어 | 시민 친화 안내 |
| [Humanities editorial seminar](humanities-editorial/DESIGN.md) | 대학 세미나·교양 강의·연구 발표·성찰적 개인 AX 프로필 | 원문 인용·작품 분석·사료 해석·노동/시간 선언 | medium-high | 인용문, 작품 스틸, 사료, 개념 대조 | KPI·사업계획·절차 안내 |

## Decision rules

- 기관장 보고 + 역할·실행체계가 핵심이면 `IBM`.
- 근거가 여러 출처이고 한 장에 정보가 많으면 `WIRED`.
- 메시지 하나와 강한 사진·생성 이미지가 핵심이면 `Apple`.
- 데이터 흐름, MCP, 보안 경계, 로컬 LLM 구조면 `Together`.
- 참여·혜택·생활 변화를 초록 계열로 친절하게 설명하면 `Wise`.
- 낯선 개념을 사람 중심으로 설명하거나 교육하면 `Claude`.
- AI 도구를 따라 하게 하거나 프롬프트·결과 검토를 실제 화면과 이미지로 가르치면 `AI Visual How-to`.
- 사업 출범과 3~4개 추진축을 역동적으로 보이면 `HP`.
- 성능·인프라·비교 수치가 핵심이면 `NVIDIA`.
- 문학·철학·영화·역사·문화연구를 원문, 번역, 사료, 장면, 해석의 순서로 읽어내면 `Humanities`.
- AX를 업무혁신 홍보가 아니라 반복노동에서 시간과 삶의 주도권을 회수하는 개인적 노동운동으로 서술하면 `Humanities`.

If two contracts both fit, pick by evidence type, not personal taste. Do not merge more than two contracts in one deck. Within one slide, use one contract only.

## Design Diversity deck packs (60, with native templates)

[design-diversity/INDEX.md](design-diversity/INDEX.md) holds 60 further deck styles vendored from **Design Diversity** by Design Diversity contributors (GitHub `epoko77-ai/design-diversity`, MIT, https://design-diversity.vercel.app/). Each pack is a full spec (`DESIGN.md`), tokens, and an editable native `template.pptx` of about 20 slides under `assets/design-library/design-diversity/<slug>/`. The templates are not committed to this repository; `python scripts/fetch_design_diversity_templates.py` fetches them from the original repository and verifies their hashes.

Open that index when the ten contracts above do not fit, when the user asks for a wider choice or names a pack, or when a ready template would save a build from scratch — consulting and IR decks, keynotes, engineering diagrams, infographic reports, editorial and brand books, and presentation-style ministry briefings. The packs keep their own fonts and palettes; the differences from this library's defaults, and the attribution to keep, are stated in that index.

## Korean font gate

Contracts map typography to the user's installed Korean families. Use the exact named family for every weight. Most contracts use `에이투지체 8 ExtraBold`, `에이투지체 6 SemiBold`, and `에이투지체 4 Regular`; `AI Visual How-to` uses `비트로 코어 TTF` with `Paperlogy 8 ExtraBold`, `Paperlogy 6 SemiBold`, and `Paperlogy 4 Regular`; `Humanities` uses `조선일보명조` Regular for its serif axis and the exact `KoPubWorld돋움체` Light, Medium, and Bold family names for its sans-serif axis. Never synthesize bold for `조선일보명조`, choose a generic family, or use Pretendard as a silent fallback. Verify installation in the active PowerPoint/Figma renderer before delivery.

## Theme versus layout

The style contract does not choose the information relationship. Combine it with a layout family:

- `IBM + matrix` for governance
- `WIRED + evidence collage` for issue diagnosis
- `Apple + hero visual` for vision
- `Together + directional process` for protected AI architecture
- `Wise + journey` for citizen service
- `Claude + annotated example` for training
- `AI Visual How-to + context/focus zoom` for hands-on AI training
- `HP + multi-axis` for transformation plans
- `NVIDIA + comparison chart` for capability or benchmark
- `Humanities + quotation hinge` for claim-to-interpretation transitions
- `Humanities + archival evidence split` for close reading of a work, scene, or source

Do not convert a sequence into a card grid or a comparison into a timeline merely to match a style.

## Image-model boundary

Use generated images only for atmosphere, replaceable hero art, or isolated text-free vignettes. Keep all titles, figures, charts, maps, labels, UI, logos, and official evidence editable and outside generated pixels. If a named style relies on photography and no usable image exists, generate the visual asset before assembly rather than replacing it with extra text cards.

## Common QA

- chosen contract matches audience and evidence type
- one primary accent role is consistent across the slide
- wireframe slots and reading order remain intact
- exact font family names from the selected contract are applied
- body copy remains legible at presentation distance
- title, number, chart, label, source, and connector remain native
- no source logo, copied brand art, or unlicensed proprietary font is embedded

## Source provenance

- catalog reviewed: [getdesign.md](https://getdesign.md/design-md)
- package used to inspect public templates: `getdesign` 0.6.x, MIT license
- selected source slugs: `ibm`, `wired`, `apple`, `together.ai`, `wise`, `claude`, `hp`, `nvidia`; `AI Visual How-to` is a user-workflow-derived independent contract; `Humanities` is an independent contract distilled from four user-authored university decks (149 slides total)
- adaptation date: 2026-08-10
- adaptation author: Codex agent, for the user's editable PPTX/Figma slide workflow
- `design-diversity/`: third-party work, not an adaptation. 60 PPT packs from [Design Diversity](https://design-diversity.vercel.app/) ([epoko77-ai/design-diversity](https://github.com/epoko77-ai/design-diversity), Copyright (c) 2026 Design Diversity contributors, MIT), copied unmodified at commit `a9c6336` on 2026-11-28 by Claude Code at the user's request. License text: [design-diversity/LICENSE](design-diversity/LICENSE)
