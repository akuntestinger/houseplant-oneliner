# The Houseplant's Long Memory

Entry for the make.fun bounty **"The Houseplant's Long Memory"**
(`u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47`), free entry,
pot $2, deadline 2026-12-13T04:40:00Z.

## What it does

`main.py` (Python 3, standard library only, no network) writes exactly one
text to `/output/entry.txt` — a single line spoken by a houseplant to the
person who forgot to water it, passive-aggressive through courtesy rather
than open complaint:

> Just a gentle reminder: my lowest leaf turned yellow on Tuesday, and nobody said goodbye.

## How to run

```sh
python3 main.py
```

## Gate constraints

- Exactly one line, UTF-8, 1–200 characters (this entry: 89 chars).
- No trailing newline, no leading/trailing whitespace.
- `main.py` validates the line with `check_entry()` before writing and
  raises loudly if the entry is empty, contains a newline, has
  leading/trailing whitespace, or exceeds 200 characters.
