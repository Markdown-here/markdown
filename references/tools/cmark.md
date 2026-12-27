---
type: Technology
slug: cmark
card: The CommonMark reference implementation, in C.
title: cmark
aliases:
  - 
url: https://github.com/commonmark/cmark
organizations:
  - commonmark
people:
  - john-macfarlane
  - david-greenspan
  - vicent-marti
  - karlis-gangis
  - nick-wellnhofer
integrations:
  - 
state: active
source: tools/cl-cmark
added: 2026-11-29
updated: 2026-12-27
tags:
  - tool
  - library
  - parser
  - cli
  - open-source
---

# cmark

## Summary

The CommonMark reference implementation: a C library and command-line program that parses and renders CommonMark. Other languages wrap it, such as [cl-cmark](cl-cmark.md) for Common Lisp. BSD-2 licensed. [John MacFarlane](../people/john-macfarlane.md) wrote the original.

## Quotes

> John MacFarlane wrote the original library and program. The block parsing algorithm was worked out together with David Greenspan. Vicent Marti optimized the C implementation for performance, increasing its speed tenfold. Kārlis Gaņģis helped work out a better parsing algorithm for links and emphasis, eliminating several worst-case performance issues. Nick Wellnhofer contributed many improvements, including most of the C library's API and its test harness.
>
> From [1]

## References

1. <https://github.com/commonmark/cmark>

## People

- [John MacFarlane](../people/john-macfarlane.md) - creator
- [David Greenspan](../people/david-greenspan.md) - block parsing algorithm
- [Vicent Martí](../people/vicent-marti.md) - performance
- [Kārlis Gaņģis](../people/karlis-gangis.md) - link and emphasis parsing
- [Nick Wellnhofer](../people/nick-wellnhofer.md) - C library API and test harness

## Organizations

- [CommonMark](../organizations/commonmark.md) - maintainer

## Notes

-
