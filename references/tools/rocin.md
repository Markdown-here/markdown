---
type: App
slug: rocin
card: Keyboard-only terminal app for novels and notes.
title: Rocin
aliases:
  - Scribe
url: https://ganymede-lab.github.io/rocin/
github_id: Ganymede-Lab/rocin
mastodon: https://mastodon.social/@Ganymede_lab
organizations:
  - 
people:
  - kevin-kennedy
integrations:
  - 
state: active
source: https://md-handbook.com/blog/markdown-link-no-74/
added: 2026-12-04
updated: 2026-12-27
tags:
  - tool
  - editor
  - notes
  - cli
  - python
  - yaml
  - macos
  - linux
  - free
  - open-source
---

# Rocin

## Summary

Keyboard-only terminal writing app for novels, notes, and worldbuilding. Every chapter and note is a plain Markdown file with YAML frontmatter, so the same files open in Vim, [Obsidian](obsidian.md), or [iA Writer](ia-writer.md). It uses WordStar 4.0 key chords and a [Scrivener](scrivener.md)-style binder that keeps the ordered manuscript beside character, place, and timeline notes. [1] [2]

`[[Wikilinks]]` and YAML fields like `pov:` both count as links, with a backlinks panel and a split pane for reading a linked note next to your draft. A companion command-line tool, Scribe, captures notes, queries frontmatter across a project, and compiles the manuscript from any shell. [1] [2]

## Quotes

> A terminal writing app for novels, notes, and worldbuilding. Organize chapters beside your draft, keep character and lore research within reach, and own every word as portable plain-text Markdown files.
>
> From [1]

## References

1. <https://ganymede-lab.github.io/rocin/>
2. <https://github.com/Ganymede-Lab/rocin>
3. [Roadmap](https://github.com/Ganymede-Lab/rocin/blob/main/ROADMAP.md)
4. [Changelog](https://github.com/Ganymede-Lab/rocin/blob/main/CHANGELOG.md)
5. [Mastodon](https://mastodon.social/@Ganymede_lab)

## People

- [Kevin Kennedy](../people/kevin-kennedy.md) - creator

## Notes

- MIT license. Needs Python 3.11 or later on macOS or Linux. [1]
- Install with Homebrew: `brew install ganymede-lab/tap/rocin`, or with pipx from the GitHub repo. [2]
- Try it with the built-in Don Quixote demo: `rocin --demo`. [1]
