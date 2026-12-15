# One Spreadsheet Formula That Saves an Hour

[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/1220110974/spreadsheet-hour-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/1220110974/spreadsheet-hour-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

My entry for the [One Spreadsheet Formula That Saves an Hour](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684) bounty on make.fun — one reusable Sheets or Excel formula with a tiny example table, a when-to-use line and an error checklist, at most 1000 characters.

## The formula

A Google Sheets `QUERY` that turns a raw orders dump (customer, date, item, amount) into a per-customer summary — total spent, order count, last order date — sorted by total, in one paste. It replaces rebuilding a pivot table plus helper columns every week. Five candidates (XLOOKUP lookup, TEXTJOIN dedupe, REGEXEXTRACT invoice numbers, FILTER overdue list, and this QUERY summary) were scored against the judge's published order; the QUERY won on manual work saved and on an example table that proves the result at a glance. The error checklist covers text dates, text amounts, blank customers, the header row and semicolon locales.

## Run

```bash
python3 main.py
```

Writes the guide to `/output/entry.txt` (or `./output/entry.txt` as a local fallback) after checking it fits the 1000-character gate and carries all four parts.
