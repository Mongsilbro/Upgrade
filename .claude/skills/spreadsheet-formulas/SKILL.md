---
name: spreadsheet-formulas
description: "Use when writing or fixing spreadsheet formulas (엑셀·한셀 수식)."
---

# Spreadsheet formulas: test on messy rows before handing over

Ideas (not text) from: Z. Ma, B. Zhang, J. Zhang, J. Yu, X. Zhang, X. Zhang, S. Luo, X. Wang, J. Tang, "SpreadsheetBench: Towards Challenging Real World Spreadsheet Manipulation", 2024 (arXiv:2406.14991). Written from scratch; see `UPGRADES.md`.

Why: on 912 real questions from Excel forums, models fell far short of people, and the benchmark judged a solution correct only if it also worked on several other copies of the sheet with different values. A formula that gives the right number on the row you looked at often breaks on blanks, numbers stored as text, missing keys, or when it is filled down.

For editing an .xlsx file itself, use the xlsx skill; for numbers you compute yourself, `compute-with-code`.

## Steps

1. **Pin the setting.** Program and version (Excel 365 / 2016, 한셀, Google Sheets), sheet layout (header row, ranges, which cell the formula goes in), and whether it will be filled down or across. If unknown, ask once or state an assumption. Avoid 365-only functions (XLOOKUP, FILTER, UNIQUE, LET, TEXTJOIN in old versions) unless the target has them; give an INDEX/MATCH or SUMPRODUCT fallback otherwise.
2. **Write the formula** with `$` anchors chosen for the fill direction, ranges covering the whole data (or a table/whole-column reference), and explicit handling of "not found" (IFERROR / IFNA with a visible value, not a silent 0).
3. **Build a test sheet** of 5–10 rows including: a blank, a number stored as text (`"200"`), a missing lookup key, a duplicate key, a zero, and the last row of the range. Write expected results by hand for each.
4. **Evaluate it for real** when a shell is available: write the rows and the formula with openpyxl, recalculate with LibreOffice (`soffice --headless --convert-to csv --outdir out test.xlsx`), and compare with the expected values. LibreOffice ≈ Excel for common functions; note it when a function may differ.
5. **Fix and retest** until every row matches, or say which case the formula does not handle.

## Report

Give the formula, where to put it and how to fill it, then one line:
`수식 점검: 시험 행 N개(빈칸·텍스트 숫자·없는 키 포함) — 일치 A, 처리 못 함 B(이유)` or `수식 점검: 미실행(이유)`.
Mention any data fix the user needs (e.g. convert text numbers) instead of hiding it in the formula.
