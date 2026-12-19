---
type: Article
slug: commonmark-vs-gfm-formatarc
title: "CommonMark vs GitHub Flavored Markdown (GFM): Differences and Examples"
url: https://formatarc.com/en/blog/commonmark-vs-gfm/
people:
  - naoki-mori
organizations:
  - commonmark
  - github
date: 2026-05-13
state: active
best_for: spec
source: Bob
added: 2026-12-18
updated: 
tags:
  - article
  - commonmark
  - free
---

# CommonMark vs GitHub Flavored Markdown (GFM): Differences and Examples

## Summary

A guide from [FormatArc](../tools/formatarc.md) on where [CommonMark](../organizations/commonmark.md) stops and [GitHub](../organizations/github.md) Flavored Markdown starts. GFM adds five extensions on top of the core spec: tables, strikethrough, task lists, extended autolinks, and disallowed raw HTML. Alerts, emoji, mentions, Mermaid, math, and footnotes work on GitHub.com but aren't part of the GFM spec. The article runs the same snippets through [Marked](../tools/marked-js.md), [markdown-it](../tools/markdown-it.md), [remark](../tools/remark-unified.md), and GitHub's own API to show where "GFM-compatible" parsers still differ. It also covers line breaks and which dialect tools like [GitLab](../organizations/gitlab.md), [Obsidian](../tools/obsidian.md), and [Hugo](../tools/hugo.md) use. [1]

See also the [CommonMark spec](commonmark-spec.md) and the [GFM spec](gfm-spec.md).

## References

1. <https://formatarc.com/en/blog/commonmark-vs-gfm/>

## People

- [Naoki Mori](../people/naoki-mori.md) - author
