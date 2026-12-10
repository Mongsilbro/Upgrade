---
name: sql-answer-check
description: "Use when writing SQL or pandas to answer a data question (건수, 합계)."
---

# SQL answer check

Source: ideas from Shen et al., *Understanding, Detecting, and Repairing Real-World In-Context-Learning-Based Text-to-SQL Errors*, 2025 (arXiv:2501.09310, FSE 2026); Lei et al., *Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows*, 2024 (arXiv:2411.07763); Li et al., *Can LLM Already Serve as A Database Interface? (BIRD)*, 2023 (arXiv:2305.03111). Ideas only, no text reused.

Why: most wrong queries run without error and return a plausible number. The common causes are semantic: a guessed column or code value, a join that multiplies rows, NULLs dropped by a filter or `COUNT(col)`, an off-by-one date range. Real schemas with messy values make this worse, and asking a model to "fix" a query without new evidence often breaks correct ones.

## When

Writing a query (SQL, pandas, Excel filter) whose result will be reported as an answer. Not for schema migrations (`database-migrations`) or plain arithmetic on given numbers (`compute-with-code`).

## Steps

1. **Pin the question.** Write what each term maps to: which table/column is "매출", which status counts as "처리 완료", whether the period end is inclusive, which timezone. Unclear mapping: `ambiguity-check`.
2. **Look at the values before filtering on them.** `SELECT DISTINCT col, COUNT(*)` (or `value_counts()`) on every column used in WHERE or GROUP BY. Use the codes actually stored ('Y'/'N', '1', '완료 ', mixed case), not guessed ones.
3. **Probe each join.** Compare row counts before and after; if they grow, the key is not unique and SUM/COUNT is inflated. Check how many rows an inner join drops.
4. **Check NULLs and edges.** Count NULLs in filtered and aggregated columns; know that `COUNT(col)`, `AVG` and `col <> 'x'` skip them. Test the first and last day of the range.
5. **Cross-check the result** one independent way: a smaller hand-countable slice, a total that should match a known figure, or the same number by a second query written differently.
6. **Report** the number with the query, the mapping from step 1, and any assumption still open. When a check fails, change the query because of what the probe showed, not by rewriting until it looks right.

## Avoid

- Reporting a figure from a query that only "ran without error".
- `SELECT DISTINCT` or `LIMIT` added to hide duplicates or long output.
- Claiming a check was run when it was only reasoned about; if the database is not reachable, list the checks the user should run.
