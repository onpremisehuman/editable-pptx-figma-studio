# User PPT house style: AI 활용사례 전파

Use this reference when the user asks for `내 스타일`, `제 PPT 스타일`, `AI 활용사례 전파 스타일`, or a similar internal training/how-to deck without a stronger named reference.

## Evidence and authority

- Source: user local work in `C:\Users\a\Desktop\AI 활용사례 전파`
- Corpus: 21 PPTX files, 1,227 slides, all 16:9
- Canonical sample after excluding revisions and delivery duplicates: 12 decks, 419 slides
- This is a learned house style, not a frozen template. A newly supplied deck or explicit direction overrides it.

## Visual thesis

Make the evidence visible first. Put an actual screenshot, photo, generated illustration, infographic, or process diagram on the slide, then use large conversational copy to explain only what the audience should notice and why it matters.

The deck should feel like a capable colleague walking public-sector staff through a real result: direct, legible from a room, practical, and occasionally witty. It is not a minimalist keynote and not a card-dashboard UI.

For a formal executive or government-report deck, combine this surface style with [government-work-report/DESIGN.md](government-work-report/DESIGN.md): select an appropriate raw-original scene family and infographic grammar, then apply this reference's user-specific font hierarchy, evidence density, screenshot treatment, and conversational voice. Do not impose a fixed five-scene or dark/light sequence unless the selected source set actually uses it.

## Canvas and shell

- 16:9. Use 13.333×7.5 inches for PPTX and 1920×1080 reference pixels for Figma.
- Default content slide: white canvas with a saturated blue top rail about 70 px high.
- Top-rail title starts about 24 px from the left and is vertically centered.
- Keep main content inside roughly 48–80 px side margins and below the rail.
- Use a small page number at bottom left and source/copyright line at bottom right when provenance matters.
- Full-blue slides are reserved for the cover, major section dividers, and Q&A/closing.

## Palette

- primary blue: `#0032C0`
- action/link blue: `#0167FF`
- secondary bright blue: `#0066FF`
- light information panel: `#DCE6F2`
- white: `#FFFFFF`
- body ink: `#000000`
- secondary gray: `#898989`
- notice highlight: `#FFFF00`, used behind a short phrase only

Blue provides the shell and navigation. Yellow marks one phrase the audience must notice. Do not scatter many accent colors across the page.

## Typography

Use this family priority without reordering it: `에이투지체 → 페이퍼로지 → KoPubWorld돋움체`. Choose the first family confirmed in the active renderer and preserve the measured size hierarchy. If none is available, do not mutate the user's font installation. Ask the user to install an official desktop TTF/OTF through the operating system's standard UI, or use the closest already-confirmed Korean family after disclosing the substitution. Never use `Noto Sans KR`, `Noto Sans CJK KR`, or Pretendard as the fallback. Map intent to the family's named weights instead of synthetic bold:

- cover title: `에이투지체 7 Bold` or `8 ExtraBold`, 96–125 px on a 1920×1080 Figma reference canvas
- section divider: `에이투지체 6 SemiBold` or `7 Bold`, about 96 px; allow a 64 px parenthetical/subtitle
- content-slide top rail: `에이투지체 4 Regular` or `5 Medium`, about 48–59 px
- main explanatory copy: `에이투지체 4 Regular`, 43–48 px; use 37–43 px for denser comparison slides
- subhead or callout: `에이투지체 5 Medium` or `6 SemiBold`, 37–48 px
- screenshot caption and supporting note: 27–32 px
- footer/source/page number: 21–24 px

When falling back, keep weight intent equivalent: Paperlogy uses the same numbered weight names; KoPub uses `Bold` for display/subheads and `Medium` for ordinary copy and rails. For PowerPoint, write the exact installed face into Latin, East Asian, other, and complex-script font slots. Use `Paperlogy 4 Regular` for ordinary body, `5 Medium` for stronger body, `6 SemiBold` for labels and subheads, `7 Bold` for titles, and `8 ExtraBold` for large display text. Do not use generic `Paperlogy` plus a synthetic Bold switch.

Measured source distribution supports these defaults: the character-weighted median is 36 pt; the most-used sizes are 36, 20, 28, 40, 24, and 32 pt; the median slide maximum is 40 pt and the upper quartile is 44 pt. Multiply source PowerPoint points by 4/3 when translating the 1440×810 originals to 1920×1080 Figma pixels.

Do not silently shrink body text to fit. Shorten the copy or split the slide.

## Information density

The user's decks are evidence-rich rather than sparse:

- target about 110–215 Korean characters on a normal content slide
- median baseline: 150 characters, 4 text shapes, 1 image
- allow 215–325 characters for a comparison, policy summary, or dense evidence slide only when the text remains at least 37 px
- use 2–3 images for a process, before/after, or comparison; otherwise prefer one dominant visual
- count screenshot UI text as visual evidence, not as readable body copy

One slide still needs one takeaway. Information density comes from visible evidence plus selective explanation, not from many small cards.

## Content simplification

1. Preserve the exact screenshot, result, quote, number, command, or artifact that proves the point.
2. Write the takeaway as one conversational sentence.
3. Add only the minimum context needed to understand the evidence: usually one short paragraph, two to four bullets, or one compact definition panel.
4. Highlight one to three short phrases with yellow or action blue.
5. Delete generic setup, repeated conclusions, and explanatory labels already visible in the screenshot.
6. If the text will not fit at the standard size, make another slide. Never solve density by turning the page into fine print.

Good copy sounds spoken: `열심히 코드를 쓰고…`, `신기하기는 한데, 이건 아니다.`, `이런 것도 혹시 아는지 물어봅니다.` A restrained rhetorical question or aside is welcome when it helps teaching.

### 공직 보고 문안 모드

정부 업무보고, 간부 보고, 내부 행정 보고처럼 발표자가 짧게 판단을 전달하는 장면에는 일반 설명문의 완결형 서술을 그대로 쓰지 않는다.

- 제목은 `~했습니다`, `~하게 되었습니다`, `~의 환경을 만듭니다` 같은 AI식 결론문보다 핵심 판단이 남는 명사구·판단구를 우선한다.
- 인과나 전환은 긴 접속문보다 `원인 → 행동 → 결과`, `A = B`, `기존 / 개선` 같은 관계식으로 압축한다.
- 제목만 읽어도 무엇이 중요한지 드러나야 한다. 예: `성과는 프로그램 수보다 동료의 행동 변화였다`보다 `프로그램 수보다 동료의 행동 변화가 중요`.
- 부제는 제목을 다시 풀어 쓰지 말고 근거 관계를 보인다. 예: `시연과 도움 → 동료의 직접 성공 경험 = 조직의 변화`.
- 명사형 종결을 기계적으로 반복하지 않는다. 발표자가 실제로 말할 판단어가 없으면 문안을 더 줄인다.
- 연도, 금액, 비율, 기관명, 고유명사는 의미 단위 전체가 한 줄에 남도록 텍스트 박스 폭을 먼저 확보한다.

## Composition patterns

Choose the pattern that best serves the evidence. Keep the blue rail/footer shell stable while varying the middle.

### Evidence left, explanation right

- Use for software walkthroughs and generated results.
- Give the screenshot or visual about 55–62% of the width.
- Put one vertically centered explanation block in the remaining column.
- A light-blue definition/caution panel may sit below the explanation.

### Full-width evidence

- Use for diagrams, infographics, maps, or screenshots that must be seen large.
- Place one short thesis above or below the evidence, not on top of it.

### Process or before/after

- Use two or three large visuals joined by thick blue arrows.
- Put the step names inside the visual flow; keep prose to a short caption.

### Three-column comparison

- Use equal light-blue fields with a short blue-labeled heading and two or three centered points in each.
- Reserve this for genuine comparison. It is not the default layout.

### Full-blue cover or divider

- Use oversized white type and very little copy.
- A cluster of product icons, one generated illustration, or translucent angular blue geometry may support the title.
- Keep section dividers simpler than the cover.

### Recap, index, or coming next

- Use a blue outer frame or rail and a light-blue inner panel.
- Show numbered steps or the next promise. Avoid decorative card grids.

## Image and NLM-style visual layer

- When the deck explains this production system or showcases its capability, use actual output captures before decorative generated imagery. Show the user's real PPTX, HTML, Figma, card-news, style-library, or exported-slide result at a readable size.
- Preserve each capture's native aspect ratio. Use contain-fit with a deliberate frame or crop only when the crop removes non-essential browser chrome; never stretch an image to fill a slot.
- A normal slide should include a meaningful screenshot, photo, illustration, infographic, map, or diagram whenever the subject has one.
- Prefer real evidence for a how-to step. Use generated editorial imagery for abstract concepts, transitions, or emotional framing.
- NotebookLM-style visual explanation is an optional layer: use it for a system map, causal chain, chronology, or stakeholder/process overview that would otherwise require a long paragraph.
- Keep imported or generated imagery on its own editable image layer. Do not rasterize text and layout into a single slide background.
- Add arrows, highlights, labels, and captions as native PPTX or Figma objects so the user can revise them.

## Prohibitions

- no tiny body copy used to rescue an overloaded slide
- no AI-style complete-sentence headings when a shorter judgment phrase or relationship formula says the same thing
- no generic SaaS dashboard or repeated rounded-card grid
- no text-only sequence when a relevant screenshot or visual exists
- no decorative stock image that competes with the evidence
- no more than one yellow-highlight cluster per content region
- no more than one dominant visual story per slide
- no recreation of user-local logos, personal data, API keys, or confidential screenshots without explicit inclusion in the current source

## Preflight questions

Before export, check:

- Can the audience state the point in one sentence?
- Is the evidence or visual large enough to understand from the room?
- Is ordinary explanatory text at least 37 px on 1920×1080?
- Is the slide near the 110–215 character working range, or is extra density justified?
- Are only one to three phrases highlighted?
- Are screenshot annotations, arrows, and explanations independently editable?
