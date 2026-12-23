---
type: Technology
slug: message-md
title: message_md
aliases:
  - 
url: https://github.com/thephm/message_md
organizations:
  - 
people:
  - the-phm
integrations:
  - 
state: active
source: personal use
added: 2026-11-29
updated: 2026-12-22
tags:
  - tool
  - library
  - converter
  - python
  - open-source
---

# message_md

## Summary

Python library that holds messages and converts them to Markdown, with the supporting classes for people, groups, settings, configuration, and attachments. App-specific converters only need to parse their own export format. Every converter that uses it gets the same command-line options, such as the output folder and the date to start from. MIT licensed.

## Quotes

>

## References

1. <https://github.com/thephm/message_md>

## People

- [The PHM](../people/the-phm.md) - creator

## Notes

- Used by [signal_jsonl_md](signal-jsonl-md.md), [linkedin_md](linkedin-md.md), and [sms_backup_md](sms-backup-md.md).
- By default it only converts messages from today. Use `-b 1970-01-01` to convert everything.
