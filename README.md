# One Spreadsheet Formula That Saves an Hour

[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/tenma325/spreadsheet-formula-saves-hour/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/tenma325/spreadsheet-formula-saves-hour/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Entry for the make.fun bounty [One Spreadsheet Formula That Saves an Hour](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684) ($2 prize pool).

## The formula

```text
=SORT(UNIQUE(FILTER(TRIM(PROPER(A2:A500)),A2:A500<>"")))
```

Paste it into one empty cell in Google Sheets or modern Excel. It reads the raw names in `A2:A500`, drops the blank rows, trims stray spaces, proper-cases shouting capitals, removes duplicates and sorts what is left, spilling a clean list downwards from that single cell.

## The example

Input in `A2:A6`: `  ada lovelace `, `ADA LOVELACE`, `bob  smith `, an empty cell, and `ada lovelace` again. The spill returns exactly two rows, `Ada Lovelace` and `Bob Smith`, each once, in alphabetical order, with no blank row in between.

## When to reach for it

Use it when a sign-up sheet, an orders export or a mailing list arrives with the same person typed three different ways and you need one trustworthy list before mailing, invoicing or paying anyone. Because it is a spill, it refreshes itself when the source list changes, instead of freezing as a one-off paste — the hour it saves is the hour you no longer spend re-cleaning the same list every Monday.

## Error checklist

- A range that stops at row 500 silently drops later rows; extend both ranges together.
- The `FILTER` test must cover exactly the same rows as the cleaned range, or the results misalign.
- Figures stored as text stay text; this formula cleans names, not amounts.
- Empty cells are excluded by the `<>""` test; remove that test and blanks spill back as empty rows.

## Run

```bash
python3 main.py  # writes the entry to /output/entry.txt
```

The program checks that all four required parts are present and that its Python mirror of the formula turns the example input into the promised two names, before it writes anything.

## License

MIT — see `LICENSE`.
