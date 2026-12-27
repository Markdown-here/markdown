---
type: App
slug: paste-as-markdown
card: Pastes Markdown into LibreOffice as real formatting.
title: Paste as Markdown
aliases:
  - libre-office-paste-markdown
url: https://github.com/cclambie/libre-office-paste-markdown
organizations:
  - 
people:
  - craig-lambie
integrations:
  - 
state: active
source: https://md-handbook.com/blog/markdown-link-no-41/
added: 2026-11-29
updated: 2026-12-27
tags:
  - tool
  - converter
  - linux
  - free
  - open-source
---

# Paste as Markdown

## Summary

LibreOffice Writer extension that turns Markdown on the clipboard into real formatting when you paste: headings, lists, tables, and links instead of literal `##` and `**`. It hands the text to the Markdown filter built into LibreOffice 26.2, so it needs 26.2 or newer. Adds a toolbar button, an Edit menu entry next to Paste Special, and a Tools > Add-Ons entry. One undo reverts the whole paste. Free and open source (MPL-2.0). [1] [2]

## Quotes

> Markdown is how text arrives now. [2]

[Craig Lambie](../people/craig-lambie.md), on why he built it.

## References

1. <https://github.com/cclambie/libre-office-paste-markdown>
2. [Building 'Paste as Markdown' for LibreOffice](https://craiglambie.com/2026/08/04/building-paste-as-markdown-for-libreoffice/), Craig Lambie, 2026 - Post

## People

- [Craig Lambie](../people/craig-lambie.md) - creator

## Notes

- Version 0.1.0 is a pre-release on GitHub. It isn't on the LibreOffice Extensions site yet. [1] [2]
- Tested only on the Flatpak build of LibreOffice 26.2 on Linux. The author expects other platforms to work but hasn't checked them. [1] [2]
- Most of the post is about a bug he found: pasting mid-paragraph and pressing undo could delete nearby text. The extension now moves to a paragraph boundary before it pastes. [2]
