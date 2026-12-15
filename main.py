#!/usr/bin/env python3
"""One Spreadsheet Formula That Saves an Hour.

Writes one formula guide to /output/entry.txt, at most 1000
characters, with the four parts the judge asks for in order:
the formula, a tiny example table, a when-to-use line, and an
error checklist.

Choosing the formula
--------------------
Five candidates, scored against the judge's published order:
works exactly as written first, real manual work saved second,
clear example third, real error traps fourth.

1. XLOOKUP price lookup: works, but saves minutes, not an hour,
   and every entrant will bring one.
2. TEXTJOIN + UNIQUE to dedupe a mailing list: handy, yet the
   example needs explaining and the saving is one cleanup.
3. REGEXEXTRACT invoice numbers from bank text: clever, but it
   breaks on the first bank that changes its wording.
4. FILTER overdue invoices: useful, though it only lists rows
   the reader still has to total by hand.
5. QUERY customer summary: one paste turns a raw orders dump
   into per-customer totals, order counts and last-order dates,
   sorted by money owed. It replaces rebuilding a pivot table
   plus three helper columns every week, and the example table
   proves the result at a glance.

Draft 5 wins. The formula names its sheet (Google Sheets), its
columns are the ones in the example, and the checklist covers
the traps that actually bite QUERY: text dates, text amounts,
blank customers, the header row, and semicolon locales.
"""

import os
import sys

# The guide itself. Columns: A customer, B date, C item, D amount.
# QUERY groups by customer, so each customer appears once, with
# the sum of D, the count of orders, and the latest date in B,
# biggest total first. Blank customers are filtered out, and the
# range starts at row 2 so the header is never grouped as data.
ENTRY = """Google Sheets: one paste turns a raw orders dump into a customer summary.

=QUERY(A2:D,"select A,sum(D),count(A),max(B) where A<>'' group by A order by sum(D) desc label A 'Customer',sum(D) 'Total',count(A) 'Orders',max(B) 'Last order'",0)

Example (A Customer, B Date, C Item, D Amount):
Mia | 2026-12-01 | Mug | 40
Leo | 2026-12-02 | Lamp | 75
Mia | 2026-12-09 | Mug | 25
Result:
Customer | Total | Orders | Last order
Leo | 75 | 1 | 2026-12-02
Mia | 65 | 2 | 2026-12-09

When to use: every week a shop or invoice export lands and you would rebuild a pivot table plus helper columns to see who bought most, how often, and who went quiet.

Error checklist:
- Dates stored as text: max(B) lies. Format B as a real date.
- Amounts as text ("$40"): sum(D) skips them. Strip symbols, use VALUE.
- Blank customer rows: already excluded by where A<>''.
- Header grouped as a customer: keep the range starting at A2.
- Semicolon locale: swap the formula's commas for semicolons.
"""

# The gate takes UTF-8 text of 1 to 1000 characters, not blank.
LIMIT = 1000


def check(text):
    """Refuse anything the gate would refuse, before writing."""
    if not text.strip():
        raise ValueError("the entry is blank")
    if len(text) > LIMIT:
        raise ValueError(
            "the entry is %d characters; the limit is %d"
            % (len(text), LIMIT)
        )
    for part in ("=QUERY(", "Example", "When to use", "Error checklist"):
        if part not in text:
            raise ValueError("the entry is missing %r" % part)
    return text


def main():
    text = check(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote %d characters to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
