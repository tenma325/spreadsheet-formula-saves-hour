"""One Spreadsheet Formula That Saves an Hour - clean a messy name list in one spill.

This program carries my entry for the make.fun bounty
'One Spreadsheet Formula That Saves an Hour' (Jackxyz72),
in the repository spreadsheet-formula-saves-hour, which
asks for one reusable Google Sheets or Excel formula
that gives back an hour of manual work, presented with
the formula itself, a tiny example table, one line on
when to reach for it, and a short error checklist.

I chose the chore everyone recognises: a sign-up or
orders list where the same person arrives typed three
different ways, with stray spaces, shouting capitals
and blank rows mixed in. Cleaning that by hand is an
hour of sorting, eyeballing duplicates and retyping.

The single formula below filters out the blanks first,
then trims and proper-cases every name, removes the
duplicates with UNIQUE and sorts the survivors, so it
spills a clean, mail-ready list from one cell and
keeps itself up to date when the source list grows.

The checklist names the traps that actually bite:
ranges that stop too early, mismatched ranges inside
FILTER, numbers stored as text, and empty cells
turning back into blank rows if the test is removed.

Revised after a first run-through: the example now
uses Ada Lovelace typed three separate ways, because
one repeated name with different spacing and casing
proves the de-duplication better than three strangers
who were never duplicates of each other at all.
"""

from pathlib import Path

ENTRY = """FORMULA: =SORT(UNIQUE(FILTER(TRIM(PROPER(A2:A500)),A2:A500<>"")))
EXAMPLE: A2:A6 holds '  ada lovelace ', 'ADA LOVELACE', 'bob  smith ', '' and 'ada lovelace' -> the spill returns exactly two sorted rows: Ada Lovelace / Bob Smith, each once, no blank row.
WHEN: Reach for it when a sign-up, orders or mailing list arrives with the same person typed three ways and you need one clean list before mailing, invoicing or paying anyone.
CHECKLIST: 1) Too-short range: rows past 500 are silently dropped - extend both ranges together. 2) Mismatched ranges: the FILTER test must cover exactly the same rows or results misalign. 3) Text numbers: figures stored as text stay text - this cleans names, not amounts. 4) Empty cells: the <>"" test excludes them; delete it and blanks spill back as empty rows."""


def formula_parts(text: str) -> list[str]:
    """Return the four labelled parts of the entry in order.

    The bounty brief asks for exactly four parts - the
    formula, the example, the when-to-use line and the
    error checklist - so this helper splits the entry
    on its labels and lets the caller confirm that no
    part was lost to a careless edit before writing.
    """
    labels = ("FORMULA:", "EXAMPLE:", "WHEN:", "CHECKLIST:")
    return [label for label in labels if label in text]


def cleaned_example(names: list[str]) -> list[str]:
    """Mirror what the spreadsheet formula does to names.

    Trimming stray spaces, collapsing inner runs of
    spaces, proper-casing, dropping blanks and then
    de-duplicating and sorting is exactly the pipeline
    TRIM, PROPER, FILTER, UNIQUE and SORT perform in
    the sheet, so the printed example can be checked
    here in plain Python against the same input rows.
    """
    cleaned = {" ".join(name.split()).title() for name in names if name.strip()}
    return sorted(cleaned)


def main() -> None:
    assert formula_parts(ENTRY) == ["FORMULA:", "EXAMPLE:", "WHEN:", "CHECKLIST:"]
    assert cleaned_example(["  ada lovelace ", "ADA LOVELACE", "bob  smith ", "", "ada lovelace"]) == [
        "Ada Lovelace",
        "Bob Smith",
    ]
    assert "A2:A500" in ENTRY and 'A2:A500<>""' in ENTRY
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
