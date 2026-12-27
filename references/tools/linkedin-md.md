---
type: App
slug: linkedin-md
card: Converts a LinkedIn data export into Markdown.
title: linkedin_md
aliases:
  - 
url: https://github.com/thephm/linkedin_md
organizations:
  - 
people:
  - the-phm
integrations:
  - message-md
  - hal-md
state: active
source: personal use
added: 2026-11-29
updated: 2026-12-27
tags:
  - tool
  - converter
  - cli
  - python
  - open-source
---

# linkedin_md

## Summary

Converts the CSV files from a [LinkedIn data export](https://www.linkedin.com/help/linkedin/answer/a1339364/downloading-your-account-data) into Markdown files. A second script reads your LinkedIn connections export and updates each person's Markdown profile with their current position. Needs Python 3 and PyYAML. MIT licensed.

## Quotes

>

## References

1. <https://github.com/thephm/linkedin_md>

## People

- [The PHM](../people/the-phm.md) - creator

## Notes

- Depends on [message_md](message-md.md). The positions script works on [hal_md](hal-md.md)-style person files with a `## Positions` section.
- Doesn't handle attachments.
