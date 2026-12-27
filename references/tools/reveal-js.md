---
type: Technology
slug: reveal-js
card: The longest-running HTML presentation framework.
title: reveal.js
aliases:
  - 
url: https://revealjs.com/
organizations:
  - 
people:
  - 
integrations:
  - 
state: watch
source: https://www.pkgpulse.com/guides/slidev-vs-marp-vs-revealjs-code-first-presentations-2026
added: 2026-11-22
updated: 2026-12-27
tags:
  - tool
  - slides
  - library
  - web
  - free
  - open-source
---

# reveal.js

## Summary

The longest-running HTML presentation framework, with a large plugin ecosystem and almost unlimited layout control. Slides can be written in Markdown through its Markdown plugin, but the deck itself is an HTML page, so the source isn't plain Markdown.

## Ways to use it from Markdown

- [Quarto](quarto.md) renders Markdown to a reveal.js deck.
- [reveal-md](https://github.com/webpro/reveal-md) serves a Markdown file as a reveal.js deck from the command line.
- [vscode-reveal](https://github.com/czhiling/vscode-reveal) previews a Markdown file as a reveal.js deck in VS Code.

## References

1. <https://revealjs.com/>
2. <https://github.com/hakimel/reveal.js>

## Notes

- The source is HTML with Markdown inside, so it doesn't read as plain Markdown on GitHub or in OneDrive.
- PDF export goes through the browser's print view or a separate tool such as DeckTape. There's no PowerPoint export.
- Takes more setup and styling than [Marp](marp.md).
