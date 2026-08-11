# IBM enterprise grid — slide design contract

Source inspiration: the public `ibm` analysis distributed by [getdesign.md](https://getdesign.md/) through the MIT-licensed `getdesign` package. This is an independent slide adaptation, not an IBM brand guide. Do not copy IBM logos or proprietary page furniture.

## Visual thesis

Use a flat, square, disciplined enterprise grid. Let alignment, thin rules, white space, and one decisive blue create authority. The slide should feel suitable for an institutional decision room, not like a SaaS dashboard.

## Use when

- executive reports, implementation plans, governance, operating models
- dense comparisons, role matrices, KPI panels, decision agendas
- the audience values order, traceability, and institutional confidence

Avoid for emotional storytelling, playful campaigns, or photography-led citizen stories.

## Tokens

- canvas: `#FFFFFF`
- soft row: `#F4F4F4`
- strong row: `#E0E0E0`
- ink: `#161616`
- muted ink: `#525252`
- action blue: `#0F62FE`
- deep blue: `#002D9C`
- success: `#24A148`
- warning: `#F1C21B`
- error: `#DA1E28`
- radius: `0–4 px`; shadows: none

Use blue for the active decision, current stage, or one emphasized number. Do not spread it across every panel.

## Korean typography

- conclusion title: `에이투지체 7 Bold`, 58–72 px
- section or giant number: `에이투지체 4 Regular`, 72–116 px
- panel heading: `에이투지체 6 SemiBold`, 28–34 px
- body: `에이투지체 4 Regular`, 24–30 px
- metadata and source: `에이투지체 3 Light`, 18–22 px

Treat every A2Z weight as a separate font family. Never set `에이투지체` and simulate bold.

## Composition grammar

1. Start from a 12-column grid with 96 px outer margins.
2. Use full-height vertical rules or horizontal row bands to expose structure.
3. Prefer 2:1 or 1:1 column splits and flush edges over floating cards.
4. Use one blue tile or rule as the decision anchor.
5. Keep charts flat, direct-labeled, and aligned to the same grid.

Best scene pairings: executive summary, role matrix, before/after comparison, phased roadmap, KPI scorecard, decision request.

## Evidence treatment

Screenshots and photos sit inside square frames without drop shadows. Crop documentary evidence tightly and label it with a small blue index tab. Keep numbers, axes, and captions as native text.

## Prohibitions

- no pill-heavy UI, glass, gradients, or soft card clouds
- no more than one primary blue emphasis region per slide
- no 5-column grid of identical decorative cards when a table or matrix is clearer
- no synthetic font weights or proprietary IBM marks

## Editable-layer contract

Keep title, rules, rows, cells, labels, numbers, and charts native. Use SVG only for complex maps or networks. Name layers by semantic role: `Decision`, `Evidence`, `Row`, `Metric`, `Source`.
