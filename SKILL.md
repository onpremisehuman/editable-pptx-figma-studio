---
name: editable-pptx-figma-studio
description: Create, revise, export, and visually verify editable PPTX presentations, Figma Slides decks, Figma card-news, and browser-editable HTML Slides from Korean or English content. Use when the user asks for PowerPoint, PPTX, Figma Slides, HTML slides, editable slides, card-news, slide wireframes, public-sector or training decks, style-library selection, image-assisted presentation design, or multi-format delivery.
---

# Editable PPTX · Figma Studio

Create editable slide and card-news artifacts through a wireframe-first workflow. Keep text, numbers, shapes, charts, arrows, labels, and citations native to the final editor. Use raster layers only for photos, screenshots, illustrations, and generated images.

HTML Slides are supported as an optional browser-native route. Do not treat HTML as the default artifact when PPTX or Figma better matches the user's editing surface.

## Choose the output surface

- When the user has not already named an output surface, ask this before wireframing or building: `어떤 형식으로 만들까요? PPTX / Figma / HTML`.
- Present exactly these three primary choices: **PPTX**, **Figma**, and **HTML**. Briefly label them `PowerPoint 편집`, `Figma 협업·레이어 편집`, and `브라우저 편집·배포` when the distinction helps.
- Treat `슬라이드`, `카드뉴스`, `자료`, or `결과물` alone as format-unspecified. Do not silently choose HTML merely because an HTML workflow or starter is convenient.
- Skip the question only when the user already specified a format, supplied a native source that must be edited in place, or explicitly requested multiple formats.
- Default to **PPTX** for government, executive, workshop, briefing, and general office presentation work.
- Default to **Figma Slides** when collaborative editing, browser sharing, or Figma-native continuation is central.
- Default to **Figma Design card-news** for square or portrait social content and independent PNG export.
- Use **HTML Slides** when browser editing, responsive presentation, keyboard navigation, local sharing, or print-to-PDF is central.
- Use **dual output** only after one approved content plan and wireframe; do not redesign the narrative separately for each surface.
- If the user does not answer and the interaction can safely continue with a fallback, use PPTX for office presentations, Figma for collaborative card-news, and HTML for browser-native delivery; state the fallback before building.

Read [prerequisites.md](references/prerequisites.md) when setting up a new machine or diagnosing missing applications, fonts, runtimes, or connectors.

## Work in two passes

1. Build the content plan: audience, one-sentence conclusion, slide titles, body copy, evidence, source, and image intent.
2. Produce a fast wireframe showing text volume, infographic relationship, screenshot or image placement, and reading order.
3. Ask for user corrections at the wireframe stage.
4. Select one `DESIGN.md` contract and one layout relationship.
5. Build the final editable artifact from the approved wireframe.
6. Render every page, inspect every page, repair only visible or structural defects, and deliver the source plus previews.

Read [workflow.md](references/workflow.md) for the detailed sequence and speed rules.

## Select a design contract

Read [design-library/INDEX.md](references/design-library/INDEX.md) when the user asks for options or has not supplied a style. Choose from audience, message, evidence type, and information density. Preserve the approved wireframe slots while changing visual treatment.

- Read [ai-visual-howto/DESIGN.md](references/design-library/ai-visual-howto/DESIGN.md) for AI education, software tutorials, screen evidence, and image-assisted explanation.
- Read [humanities-editorial/DESIGN.md](references/design-library/humanities-editorial/DESIGN.md) for literature, philosophy, film, history, cultural studies, and thesis-led seminar presentations built from quotations, archival images, close reading, and interpretation. Also use it for reflective personal AX profiles about reclaiming time, agency, and the margin to live.
- Read [government-work-report/DESIGN.md](references/government-work-report/DESIGN.md) for dense public-sector work reports and executive briefing pages.
- Read [user-ppt-style.md](references/user-ppt-style.md) when the user says `내 스타일` or references their prior PowerPoint work.
- Read [slide-layout-library.md](references/slide-layout-library.md) when the information relationship or layout family is undecided.
- Read [design-diversity/INDEX.md](references/design-library/design-diversity/INDEX.md) when the user wants a wider choice of deck styles, names a Design Diversity pack, or a ready native `template.pptx` fits the job. These 60 packs are third-party work by Design Diversity contributors (`epoko77-ai/design-diversity`, MIT); keep the attribution, and follow that index for the pack fonts, which are the one exception to the fallback rule below.

When the user points to their own reference decks (`내 스타일`, a named deck, an archive), render and measure the originals before building; see `references/workflow.md` section 3-1. Verified HTML reproductions of the public work report, humanities editorial, and user PPT styles live in `assets/style-references/malthus-ai-html/`.

Never use purple as a generic AI color. Never use Pretendard, Noto Sans KR, or Noto Sans CJK KR as a fallback. In PowerPoint, apply the installed face name for the intended weight, such as `Paperlogy 4 Regular`, `Paperlogy 6 SemiBold`, and `Paperlogy 8 ExtraBold`; do not assign the generic `Paperlogy` family and rely on the Bold toggle to synthesize hierarchy.

If the preferred Korean font is not available to the active renderer, use read-only checks and report the mismatch. Never install, copy, rename, patch, subset, or rewrite a local font; never edit Windows font registry values or Office font caches; never replace a user's existing font files. Ask the user to install the official desktop font through Windows Settings/Explorer, or select the closest already-installed non-banned Korean family and disclose it. Treat a font as applied only after the real output surface reports or visibly renders that family; a font string in authoring code or an OS-level file listing is not proof.

## Build PPTX

Read [pptx-workflow.md](references/pptx-workflow.md) completely before generating or editing PPTX. Use the available presentation authoring runtime. Keep all factual text and infographics editable, render every slide, run overflow validation, and verify exact font family names in the exported PPTX.

## Build Figma Slides

Read [figma-workflow.md](references/figma-workflow.md) completely before any Figma write. Default to the local Figwright MCP route and check its connection before considering the official remote Figma MCP. Use the remote route only when the user explicitly requests it or the local Desktop, plugin, MCP server, or target-file connection is unavailable after verification; state the fallback reason. Do not request or store a Figma personal access token for either route. Use the required Figma prerequisite skills before official remote MCP calls. Create native text, frames, shapes, variables, Auto Layout, components, and groups; do not reproduce PPTX or HTML as a pasted or subordinate layout. When a required Korean font is missing, use a licensed remote-font or Desktop-plugin/local-font route first; otherwise choose an installed non-banned Korean family and disclose the substitution. Never silently substitute Noto Sans or write machine-specific local paths into repository documentation.

## Build Figma card-news

Read [figma-workflow.md](references/figma-workflow.md) and [cardnews-workflow.md](references/cardnews-workflow.md) completely. Apply the same local-Figwright-first routing used for Figma Slides. Create one independent frame per card, keep official facts and typography editable, use appropriate photos or generated images, and export one PNG per frame. Unless a narrower contract overrides it, keep Korean body text at 34 px or larger on a 1080×1350 card.

## Build HTML Slides

Read [html-slides-workflow.md](references/html-slides-workflow.md) completely. Start from `assets/html-slide-starter/` when no stronger reference exists. Keep audience-facing copy as semantic DOM text, use native SVG for diagrams, keep images replaceable, provide keyboard navigation and print styles, and inspect desktop, tablet, and mobile viewports in a real browser.

## Use images correctly

- Use user-provided or directly captured evidence first.
- Use official imagery or search photos when factual context matters.
- Use image generation for people, situations, backgrounds, illustrations, and visual analogy.
- Never bake final Korean text, dates, contact details, statistics, logos, or citations into a generated image.
- Label reconstructed examples honestly; do not present a reconstruction as an actual product capture.

## Deliver and verify

Read [quality-gates.md](references/quality-gates.md). Deliver:

- editable source: `.pptx`, Figma file or node link, or HTML entry file with assets;
- one current preview image per page or one contact sheet plus page images;
- source notes for external claims and images;
- explicit status of fonts, overflow, clipping, and editability.

Do not claim completion from source inspection alone. The final artifact must be opened or rendered through its real surface after the last edit.

## Bundled utility

Run `scripts/check-prerequisites.ps1` on a new Windows machine. Missing PowerPoint or Figma Desktop is reported as optional unless the selected route specifically requires manual PowerPoint QA or the Figma Desktop local-font plugin.
