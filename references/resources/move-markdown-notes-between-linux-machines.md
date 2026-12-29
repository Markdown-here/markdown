---
type: Article
slug: move-markdown-notes-between-linux-machines
card: Move Markdown notes with rsync and fix broken links.
title: How to Move Markdown Notes Between Linux Machines
url: https://www.tecmint.com/move-markdown-notes-between-linux-machines/
people:
  - 
organizations:
  - 
date: 2026-12-28
state: active
best_for: authoring
source: https://www.tecmint.com/move-markdown-notes-between-linux-machines/
added: 2026-12-28
updated: 
tags:
  - article
  - tutorial
  - linux
  - free
---

# How to Move Markdown Notes Between Linux Machines

## Summary

How to copy a folder of Markdown notes to another Linux machine with rsync, then find and fix the links that break.

## References

1. <https://www.tecmint.com/move-markdown-notes-between-linux-machines/>

## People

- Ravi Saive - author

## Organizations

- TecMint - publisher

## Notes

- Three things break links after a move: absolute paths, spaces in file names, and names whose upper and lower case don't match.
- The fixes: use relative paths, write a space as `%20` or put the path in angle brackets, and match the file name's case exactly.
- Includes a Python script that checks local links. It skips web links, reference-style links, and HTML image tags.
- Uses [Pandoc](../tools/pandoc.md) to turn the notes into HTML and test the links.
