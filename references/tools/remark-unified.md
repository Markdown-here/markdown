---
type: Technology
slug: remark-unified
title: remark (unified)
aliases:
  - remark-parse
  - remark-cli
url: https://github.com/remarkjs/remark
organizations:
  - unified-collective
people:
  - titus-wormer
integrations:
  - 
state: active
source: tools/mdx
added: 2026-12-05
updated: 2026-12-05
tags:
  - tool
  - library
  - parser
  - cli
  - open-source
---

# remark (unified)

## Summary

JavaScript Markdown processor built on [unified](unified.md). It parses Markdown into a syntax tree called mdast, lets plugins read and change that tree, then writes it back out as Markdown, or as HTML with the help of rehype. Because plugins work on headings, links, and code blocks as nodes, not on raw text, they can add a table of contents, lint the style, or bump every heading level without fragile regular expressions. Out of the box it follows CommonMark. Plugins add GFM (tables, task lists), frontmatter, and [MDX](mdx.md). It uses [micromark](micromark.md) to parse, and `remark-cli` runs it from the command line. Over 150 plugins exist. [Gatsby](gatsby.md) uses it to turn Markdown files into pages. MIT licensed.

Not the same project as the [remark slideshow tool](remark.md).

## Quotes

>

## References

1. <https://github.com/remarkjs/remark>
2. <https://unifiedjs.com/>

## People

- [Titus Wormer](../people/titus-wormer.md) - author

## Organizations

- [unified collective](../organizations/unified-collective.md) - maintainer

## Notes

-
