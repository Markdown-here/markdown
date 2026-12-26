---
type: App
card: Converts a Signal Android chat export into one Markdown file per conversation per day, for an Obsidian vault.
slug: signal-jsonl-md
title: signal_jsonl_md
aliases:
  - 
url: https://github.com/thephm/signal_jsonl_md
organizations:
  - 
people:
  - the-phm
integrations:
  - message-md
  - hal-md
  - obsidian
state: active
source: personal use
added: 2026-11-29
updated: 2026-12-26
tags:
  - tool
  - converter
  - cli
  - python
  - open-source
---

# signal_jsonl_md

## Summary

Converts a [Signal Android](https://signal.org/download/android/) chat export (`main.jsonl` plus its media files) into one Markdown file per conversation per day, for an Obsidian vault. Matches contacts to your people by phone number, then by Signal ID, and can add unknown groups to your config as it goes.

## Quotes

>

## References

1. <https://github.com/thephm/signal_jsonl_md>

## People

- [The PHM](../people/the-phm.md) - creator

## Notes

- Depends on [message_md](message-md.md) for the Markdown output and command-line options, and on the `Chat.md` format and Person model from [hal_md](hal-md.md). Keep the repos side by side.
