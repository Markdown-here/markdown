---
type: App
slug: pixel-and-paper
title: Pixel and Paper
aliases:
  - P&P
url: https://pixelppr.com/
github_id: the-coded-type/pixel-and-paper
organizations:
  - 
people:
  - iko
integrations:
  - 
state: active
source: https://md-handbook.com/blog/markdown-link-no-9/
added: 2026-11-29
updated: 2026-12-06
tags:
  - tool
  - converter
  - css
  - web
  - free
  - open-source
---

# Pixel and Paper

## Summary

[Iko](../people/iko.md)'s editor for laying out print pages with Markdown and CSS. You write the content in Markdown, style it with CSS, and it paginates the result with Paged.js and exports a print-ready PDF. It's meant for books, zines, and other printed work, as an alternative to InDesign or a word processor for people who already know web typography. [1] [2]

It comes in two versions. The web version runs in the browser at pixelppr.com, with the Markdown and CSS editors side by side, and only takes images from URLs. The desktop version is a local Node.js server that watches a folder, so you edit in any text editor (Obsidian, VS Code) and the preview updates in Chrome. It also takes local images, subfolders, and `.js` files for Paged.js plugins. Both export through Chrome's print dialog. [2]

It reads standard Markdown and GitHub Flavored Markdown. Files are joined in alphanumeric order, so numbering them (`01-intro.md`, `02-chapter.md`) sets the page order. An image with a title becomes a `<figure>` with a caption, and each heading and its content are wrapped in a `<section>` you can style. MIT license. [2]

## Quotes

> A Markdown + CSS to PDF editor and previewer built for web typography.
>
> From the [Pixel and Paper repo](https://github.com/the-coded-type/pixel-and-paper) description on GitHub [2]

## References

1. <https://pixelppr.com/>
2. <https://github.com/the-coded-type/pixel-and-paper>
3. [Pixel and Paper release](https://www.thecodedtype.com/pixel-and-paper-release), post on The Coded Type, 2026-04-14
4. [Paged.js documentation](https://pagedjs.org/en/documentation/)

## People

- [Iko](../people/iko.md) - maintainer

## Notes

- Needs a recent Chrome for accurate PDF output and, in the web version, for loading and saving files. The desktop version needs Node.js 20 or later. [2]
- In the print dialog, set margins to custom and turn on background graphics if your design uses them. [2]
- The repo has `Demo` and `Starter` templates with comments in the CSS. [2]
- Version 0.0.1 on 2026-12-06. [2]
