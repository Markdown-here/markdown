---
type: Technology
slug: mdx
card: Markdown with JSX, for components in your content.
title: MDX
aliases:
  - 
url: https://mdxjs.com/
github_id: mdx-js/mdx
opencollective: https://opencollective.com/unified
city: Amsterdam, Boise, and around the world
organizations:
  - unified-collective
people:
  - titus-wormer
integrations:
  - 
state: active
source: tools/docusaurus
added: 2026-11-29
updated: 2026-12-27
tags:
  - tool
  - library
  - open-source
---

# MDX

## Summary

Markdown with JSX: import components, such as charts or alerts, and use them inside Markdown content. An `.mdx` file mixes normal Markdown with `import` and `export` lines, JSX tags like `<Chart year={year} />`, and JavaScript expressions in curly braces, like `{1 + 1}`. The compiler turns the whole file into JavaScript, and it works with React, Preact, and Vue. Good for docs and blogs that need live examples or interactive charts. [Docusaurus](docusaurus.md) is built on it, and Gatsby supports it through its official `gatsby-plugin-mdx` plugin.

Under the hood MDX is [remark](remark-unified.md) plus the `remark-mdx` plugin, which teaches the parser JSX, imports, exports, and expressions. So you can pass any remark plugin in through the `remarkPlugins` option, such as one for GFM tables or math. Part of the [unified](unified.md) family. MIT licensed.

## Quotes

>

## References

1. <https://mdxjs.com/>
2. <https://github.com/mdx-js/mdx>
3. <https://mdxjs.com/community/about/>
4. <https://opencollective.com/unified>

## People

- [Titus Wormer](../people/titus-wormer.md) - author of remark-mdx

## Organizations

- [unified collective](../organizations/unified-collective.md) - governs the project

## Notes

-
