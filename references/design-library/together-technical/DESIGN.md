# Together technical blueprint — slide design contract

Source inspiration: the public `together.ai` analysis distributed by [getdesign.md](https://getdesign.md/) through the MIT-licensed `getdesign` package. This is an independent slide adaptation.

## Visual thesis

Alternate near-black technical chapters with bright evidence pages. Combine compact mono-style labels, precise diagrams, and one controlled orange-to-mint route accent to make infrastructure understandable without turning it into sci-fi decoration.

## Use when

- AI architecture, local LLM, data pipeline, security boundary, platform operating model
- mechanism slides that need both system precision and executive legibility
- technical proposals with screenshots, benchmarks, or staged implementation

Avoid for ceremonial reports, welfare storytelling, or slides that contain no real technical mechanism.

## Tokens

- dark canvas: `#010120`
- white canvas: `#FFFFFF`
- ink: `#000000`
- dark surface: `#313641`
- muted body: `#959494`
- orange: `#FC4C02`
- mint: `#C8F6F9`
- cyan: `#38C8FF`
- active green: `#76B900`
- radius: `3–8 px`; shadows: none

Use the accent only as one route, beam, or chapter marker. Do not introduce purple or magenta in the user's house style unless a named reference explicitly requires it.

## Korean typography

- technical declaration: `에이투지체 7 Bold`, 58–76 px
- mechanism title: `에이투지체 6 SemiBold`, 34–44 px
- node label: `에이투지체 5 Medium`, 24–30 px
- body: `에이투지체 4 Regular`, 22–28 px
- mono-like eyebrow: `에이투지체 6 SemiBold`, 18–21 px with slight tracking

## Composition grammar

1. Put the security or data boundary on canvas before placing nodes.
2. Limit the main flow to 4–7 stages and one reading direction.
3. Separate control plane, data plane, and user surface with labeled bands.
4. Use dark chapters for the proposition and risk boundary; use white chapters for evidence and operation.
5. Use small mono-style labels for protocol, stage, or status, not for paragraphs.

Best scene pairings: architecture, protected boundary, data flow, benchmark, operating model, pilot roadmap.

## Evidence treatment

Use actual UI captures, logs, benchmark charts, and system diagrams. Generated imagery is allowed only for an atmospheric opening or isolated non-factual vignette. Keep ports, labels, metrics, and security claims native and sourced.

## Prohibitions

- no arbitrary neon glow, star field, or fake terminal text
- no unreadable node maze or automatically accepted force layout
- no entire architecture baked into one PNG
- no gradients on every card

## Editable-layer contract

Keep nodes, connectors, labels, boundaries, legends, and metrics native. Put connectors behind nodes and extend endpoints under node fills. Use SVG for complex networks only, with editable text overlaid.
