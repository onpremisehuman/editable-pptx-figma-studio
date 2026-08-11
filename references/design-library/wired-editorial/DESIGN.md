# WIRED dense editorial — slide design contract

Source inspiration: the public `wired` analysis distributed by [getdesign.md](https://getdesign.md/) through the MIT-licensed `getdesign` package. This is an independent slide adaptation, not an official WIRED system.

## Visual thesis

Turn a dense evidence slide into a magazine spread. Use black, white, hairline rules, strong editorial typography, and one restrained blue link accent. Identity comes from type and hierarchy rather than containers.

## Use when

- policy background, issue diagnosis, media evidence, research synthesis
- information-heavy one-pagers with several facts that must remain scannable
- a slide needs newspaper or briefing-book authority without looking bureaucratic

Avoid for routine process diagrams, friendly service instructions, or highly branded event decks.

## Tokens

- canvas: `#FFFFFF`
- ink: `#000000`
- soft ink: `#1A1A1A`
- body gray: `#757575`
- paper gray: `#F5F5F5`
- hairline: `#E0E0E0`
- reference blue: `#057DBC`
- radius: `0 px`; shadows: none

## Korean typography

- hero or pull quote: `에이투지체 8 ExtraBold`, 68–92 px
- editorial headline: `에이투지체 7 Bold`, 48–64 px
- story heading: `에이투지체 6 SemiBold`, 28–36 px
- body: `KoPubWorld바탕체 Medium` when installed, otherwise `에이투지체 4 Regular`, 24–29 px
- kicker, byline, source: `에이투지체 6 SemiBold`, 18–22 px

Verify the exact installed family name for KoPubWorld 바탕 before use. Never fake a missing family.

## Composition grammar

1. Use a masthead rail or strong top rule, then a 3- or 4-column editorial grid.
2. Give one claim 35–50% of the visual area; let remaining facts become story rows.
3. Separate facts with hairlines and white space, not rounded cards.
4. Use black rectangles for one pull quote, finding, or chapter marker.
5. Treat small blue text as source/link metadata, never as broad decoration.

Best scene pairings: issue dossier, evidence collage, quote + data, myth/fact, research summary, chronology.

## Evidence treatment

Use documentary photos, clipped charts, screenshots, or source excerpts as editorial blocks. Preserve source labels. Generated imagery may establish atmosphere but must not imitate news clippings or fabricate evidence.

## Prohibitions

- no rounded card dashboard
- no pastel gradients or soft shadows
- no tiny body text used to force every source onto one slide
- no fake article mastheads, publication logos, or fabricated quotations

## Editable-layer contract

Keep the grid, rules, text, captions, pull quotes, and source chips native. Image crops remain separate layers. Group by `Lead Story`, `Evidence Column`, and `Source Rail`.
