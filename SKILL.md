---
name: editable-pptx-figma-studio
description: Create, revise, export, and visually verify editable PPTX presentations, Figma Slides decks, and Figma card-news from Korean or English content. Use when the user asks for PowerPoint, PPTX, Figma Slides, editable slides, card-news, slide wireframes, government or training decks, style-library selection, image-assisted presentation design, or dual PPTX/Figma delivery.
---

# Editable PPTX · Figma Studio

Create editable slide and card-news artifacts through a wireframe-first workflow. Keep text, numbers, shapes, charts, arrows, labels, and citations native to the final editor. Use raster layers only for photos, screenshots, illustrations, and generated images.

Do not introduce unsupported editor formats. Do not treat HTML slides as the default final artifact.

## Choose the output surface

- Default to **PPTX** for government, executive, workshop, briefing, and general office presentation work.
- Default to **Figma Slides** when collaborative editing, browser sharing, or Figma-native continuation is central.
- Default to **Figma Design card-news** for square or portrait social content and independent PNG export.
- Use **dual output** only after one approved content plan and wireframe; do not redesign the narrative separately for each surface.
- Ask one short choice only when the output surface or style materially changes the result. Otherwise use the defaults above.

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
- Read [government-work-report/DESIGN.md](references/government-work-report/DESIGN.md) for dense public-sector work reports and executive briefing pages.
- Read [user-ppt-style.md](references/user-ppt-style.md) when the user says `내 스타일` or references their prior PowerPoint work.
- Read [slide-layout-library.md](references/slide-layout-library.md) when the information relationship or layout family is undecided.

Never use purple as a generic AI color. Never use Pretendard as a silent fallback. Apply the exact installed font family name for each weight.

## Build PPTX

Read [pptx-workflow.md](references/pptx-workflow.md) completely before generating or editing PPTX. Use the available presentation authoring runtime. Keep all factual text and infographics editable, render every slide, run overflow validation, and verify exact font family names in the exported PPTX.

## Build Figma Slides

Read [figma-workflow.md](references/figma-workflow.md) completely before any Figma write. Use the required Figma prerequisite skills before MCP calls. Create native text, frames, shapes, variables, and groups. Treat missing required Korean fonts as a hard gate; use the documented remote-font or Desktop-plugin route instead of silently substituting.

## Build Figma card-news

Read [cardnews-workflow.md](references/cardnews-workflow.md) completely. Create one independent frame per card, keep official facts and typography editable, use appropriate photos or generated images, and export one PNG per frame. Unless a narrower contract overrides it, keep Korean body text at 34 px or larger on a 1080×1350 card.

## Use images correctly

- Use user-provided or directly captured evidence first.
- Use official imagery or search photos when factual context matters.
- Use image generation for people, situations, backgrounds, illustrations, and visual analogy.
- Never bake final Korean text, dates, contact details, statistics, logos, or citations into a generated image.
- Label reconstructed examples honestly; do not present a reconstruction as an actual product capture.

## Deliver and verify

Read [quality-gates.md](references/quality-gates.md). Deliver:

- editable source: `.pptx`, Figma file or node link;
- one current preview image per page or one contact sheet plus page images;
- source notes for external claims and images;
- explicit status of fonts, overflow, clipping, and editability.

Do not claim completion from source inspection alone. The final artifact must be opened or rendered through its real surface after the last edit.

## Bundled utility

Run `scripts/check-prerequisites.ps1` on a new Windows machine. Missing PowerPoint or Figma Desktop is reported as optional unless the selected route specifically requires manual PowerPoint QA or the Figma Desktop local-font plugin.
