---
name: batch-completeness
description: 'Use when one task applies the same work to many items (50행 분류, 민원 200건 요약, 목록 전체 번역).'
---

# Every item in, every item out

Ideas (not text) from: X. Liu, P. Dong, X. Hu, X. Chu, *LongGenBench: Long-context Generation Benchmark*, Findings of EMNLP 2024 (arXiv:2410.04199); Y. Wu, M. S. Hee, Z. Hu, R. K.-W. Lee, *LongGenBench: Benchmarking Long-Form Generation in Long Context LLMs*, ICLR 2025 (arXiv:2409.02076). Written from scratch; see `UPGRADES.md`.

Why: models that answer one question well get worse when asked to answer many in a single long response, and the later items suffer most. In practice that shows up as rows silently skipped, merged, renumbered, or answered with a vaguer template toward the end, while the reply still looks complete.

Related: `compute-with-code` (arithmetic on the items), `constraint-checklist` (many rules on one output rather than one rule on many items).

## When

Roughly 20+ items, or any list where a missing item matters (민원 건별 답변, 대상자 명단, 조문별 검토). Below that, steps 1 and 4 alone are enough.

## Steps

1. **Fix the inventory first.** Give every item a stable ID (use existing 연번/관리번호; otherwise number them in input order) and state the count: "입력 137건". If the items are in a file, count them with code, not by eye.
2. **Process in batches** of about 20–30, or one item per call when using a script or sub-agent. Carry the ID on every output line. Do not paraphrase or reorder IDs.
3. **Same depth at the end as at the start.** If later answers get shorter or more generic than early ones, that is the failure this skill exists for: redo the batch.
4. **Reconcile before reporting.** Compare input IDs with output IDs, with code when there is a file:
   ```python
   missing = sorted(set(inp) - set(out)); extra = sorted(set(out) - set(inp))
   dups = sorted({i for i in out if out.count(i) > 1})
   ```
   All three must be empty. Report the result in one line: "137건 입력, 137건 처리, 누락·중복 없음".
5. **Say what was not done.** Items deliberately skipped (blank, out of scope, unreadable) are listed by ID with the reason, never dropped silently. If the run stopped partway, say which ID is next.

## Avoid

- "이하 동일", "…", or "나머지도 같은 방식" in place of actual items, unless the user asked for a sample.
- Merging near-duplicate items without saying so.
- Claiming completeness from how long the reply looks.
