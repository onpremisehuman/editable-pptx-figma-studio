# HTML Slides Workflow

Use this route when the user requests browser-editable slides, responsive presentation, keyboard navigation, local sharing, or print-to-PDF.

## Source contract

- Keep `index.html` as the entry point and use semantic DOM text for audience-facing copy.
- Use CSS for layout and print rules, native SVG for diagrams, and replaceable `<img>` files with meaningful `alt` text.
- Do not paste full-slide screenshots as the implementation.
- Preserve exact facts and record source provenance in a visible source area, comments, or adjacent notes.

Start from `assets/html-slide-starter/` when no stronger reference exists. For the three house styles (public work report, humanities editorial, user PPT style), start from the verified style references in `assets/style-references/malthus-ai-html/` instead; they are style references only and do not yet include the edit/autosave behavior required below.

Weight-named Korean families (`Paperlogy 4 Regular`, `A2Z 7 Bold`, `KoPubWorldDotum Bold`) sometimes fail to resolve as CSS family names. Map them with `@font-face { src: local('<full name>') }` and confirm with the font check in `assets/style-references/malthus-ai-html/tools/shoot.cjs`, which flags any family that silently fell back. Replace its example content and imagery; never present example statistics as real evidence.

## Required behavior

Provide previous/next controls, Arrow and PageUp/PageDown navigation, Home/End navigation, page count, direct text-edit mode, local autosave and reset, one-slide-per-page print styles, and responsive fit without horizontal overflow.

## Visual rules

- Keep one takeaway per slide and visible body copy to six lines or fewer by default.
- Compress or split copy before reducing type.
- Protect Korean phrases, numbers with units, citations, and titles from awkward wrapping.
- `공공느낌` is a user-facing style label, not a claim of official-government template fidelity.

## QA and delivery

Serve the directory through a local HTTP server. Inspect every slide at desktop 1280×800, tablet 768×600, and mobile 375×667. Verify navigation, edit/autosave/reset, print page count, console errors, duplicate IDs, images and alt text, viewport overflow, Korean orphan lines, clipped glyphs, and font fallback after the final edit.

Return `index.html`, assets, the design contract, fresh responsive captures, and a PDF when requested. State that HTML editability is DOM/CSS based and does not automatically convert into native PowerPoint or Figma objects.
