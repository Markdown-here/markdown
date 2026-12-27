---
type: Service
slug: poe
card: Browser Markdown editor with preview and Vim mode.
title: Poe
aliases:
  - poe-editor
url: https://poemd.dev/
organizations:
  - 
people:
  - paul-chiu
integrations:
  - 
state: active
source: https://md-handbook.com/blog/markdown-link-no-22/
added: 2026-11-29
updated: 2026-12-27
tags:
  - tool
  - editor
  - web
  - free
  - typescript
  - open-source
---

# Poe

## Summary

Markdown editor that runs in the browser, with a live preview that scrolls along with your text and an optional Vim mode. There's no account and no server storage: the document is compressed into the page's URL, so you save it by bookmarking the link and share it by sending the link. It also has more than 25 text operations (sort lines, remove duplicates, change case, slugify, encode, and so on) that you can chain into reusable pipelines. It exports to Markdown or HTML, formats tables, and renders [Mermaid](mermaid.md) diagrams. Free and open source (MIT). [1]

[Paul Chiu](../people/paul-chiu.md) says it was inspired by [Dillinger](dillinger.md) and the [TypeScript Playground](https://www.typescriptlang.org/play). [1]

## References

1. <https://github.com/paulchiu/poe-editor>
2. <https://poemd.dev/>

## People

- [Paul Chiu](../people/paul-chiu.md) - creator

## Notes

- Built on the Monaco editor (the editor inside VS Code), with [markdown-it](markdown-it.md) for rendering. [1]
- Long documents make long URLs. The default limit is 32,000 characters. [1]
- In Vim mode, `p` pastes only what you yanked inside the editor. Use Ctrl+V (Cmd+V on a Mac) to paste from other apps. [1]
