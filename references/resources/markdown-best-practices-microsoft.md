---
type: Article
slug: markdown-best-practices-microsoft
card: The Markdown rules PowerShell's docs team follows.
title: Markdown best practices
url: https://learn.microsoft.com/en-us/powershell/scripting/community/contributing/general-markdown
people:
  - 
organizations:
  - microsoft
date: 
state: active
best_for: authoring
source: "c:\notes"
added: 2026-11-22
updated: 2026-12-27
tags:
  - article
  - style-guide
  - microsoft
---

# Markdown best practices

## Summary

The Markdown rules [Microsoft](../organizations/microsoft.md)'s PowerShell documentation team writes by. Not a tutorial: a concrete, enforceable style guide.

## Quotes

> 

## References

1. <https://learn.microsoft.com/en-us/powershell/scripting/community/contributing/general-markdown>

## Organizations

- [Microsoft](../organizations/microsoft.md) - publisher

## Notes

- [Microsoft](../organizations/microsoft.md)'s docs platform uses [Markdig](../tools/markdig.md), which follows the [CommonMark](../organizations/commonmark.md) spec.
- Style is enforced with the [markdownlint](../tools/markdownlint.md) VS Code extension (part of the Learn Authoring Pack).
- One blank line between blocks, never more; no trailing spaces; spaces, not tabs.
- ATX headings only, in sentence case, one H1 per file, and don't skip levels.
- Limit lines to 100 characters so Git diffs stay readable.
