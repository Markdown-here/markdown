---
type: App
slug: wako
title: wako
aliases:
  - 
url: https://wako.henryvandenbroek.com/
github_id: hbroek/wako
organizations:
  - 
people:
  - henry-van-den-broek
integrations:
  - 
state: active
source: https://md-handbook.com/blog/markdown-link-no-74/
added: 2026-12-04
updated:
tags:
  - tool
  - notes
  - web
  - linux
  - free
  - open-source
  - ai
---

# wako

## Summary

Self-hosted wiki from [Henry van den Broek](../people/henry-van-den-broek.md) that stores pages as plain GitHub Flavored Markdown in SQLite. It ships as one static Go binary with SQLite built in, so there is no database server to run, and the Docker image is built from scratch. Ask for a page as `text/markdown` (or add `.md`) and you get back exactly what you wrote. [1] [2]

One server hosts many wikis ("spaces"), each with its own members, roles, and SQLite file. It keeps full history with diffs, lets some users only suggest changes for an editor to approve, and turns headings and task lists into kanban boards. You can export a space as a zip of `.md` files and images. AI assistants can read and edit pages over MCP, but that stays off until an administrator turns it on per space. [1]

## Quotes

> A wiki that keeps plain Markdown in SQLite
>
> From the [wako website](https://wako.henryvandenbroek.com/) [1]

## References

1. <https://wako.henryvandenbroek.com/>
2. <https://github.com/hbroek/wako>
3. [Live demo](https://wako-demo.henryvandenbroek.com/demo/welcome)
4. [Docker guide](https://github.com/hbroek/wako/blob/main/deploy/docker.md)
5. [goldmark-kanban](https://github.com/hbroek/goldmark-kanban)

## People

- [Henry van den Broek](../people/henry-van-den-broek.md) - creator

## Notes

- MIT license. [1]
- Runs anywhere Docker or a Go build runs. The `linux` tag is for the Docker image; other platforms are **(verify)**. [1]
- The kanban rendering is also published on its own as goldmark-kanban, an extension for the goldmark Markdown parser. [5]
