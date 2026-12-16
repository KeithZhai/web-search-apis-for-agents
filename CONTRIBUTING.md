# Contributing

Corrections and new rows are welcome, especially from the vendors themselves. If you work on one of these APIs and your row is wrong or out of date, please fix it: you know your product best.

## Rules for every cell

1. **Source it.** Each cell needs a `source` URL to the vendor's own public documentation (API reference, docs page, official repository or package page). Blog posts, third-party articles and marketing pages are not accepted as sources.
2. **Facts only.** Describe what the API offers, in the vendor's own parameter and field names. No adjectives ("fast", "best", "most accurate"), no scores, no benchmark results.
3. **No pricing.** Prices, free tiers, rate limits and plan names change often and are left out on purpose.
4. **Generally available features.** Leave out waitlisted, sales-only or private features, or label them as such.

## How to propose a change

- **Open a pull request** that edits `data/apis.json` and reruns `python3 scripts/render.py`, or
- **Open an issue** with the cell, the correct value and the docs URL, and the maintainer will make the change.

Pull requests from a vendor about its own row are merged once the source URL checks out. Changes to another vendor's row need the source URL to show the claim.

## Adding an API

A new row is welcome if it is a public web search API that developers call from agents (HTTP API with self-serve keys). Fill every column, with sources.

## Conflict of interest

The maintainer works at TinyFish, which makes TinySearch. TinyFish's row follows the same rules as every other row. If you think any row, including TinyFish's, is unfair or wrong, open an issue.
