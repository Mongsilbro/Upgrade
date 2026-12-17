---
name: source-conflicts
description: Use when sources disagree on a fact or figure (자료마다 수치가 다름).
---

# Source conflicts

Ideas from (no text reused): Hou et al., *WikiContradict*, NeurIPS 2024 D&B (arXiv:2406.13805); Xie, Zhang, Chen, Lou, Su, *Adaptive Chameleon or Stubborn Sloth*, ICLR 2024 (arXiv:2305.13300); Wan, Wallace, Klein, *What Evidence Do Language Models Find Convincing?*, ACL 2024 (arXiv:2402.11782).

What the studies found: given passages that contradict each other, models usually answer with one side and do not mention the other unless told to look for conflicts. They favour the passage that reads as most on-topic or that agrees with their own memory, not the more reliable one, and they accept a fluent outside passage even when it is wrong.

Scope: two or more sources (files, pages, search results, your own memory) on the same point. Conflicts inside one document: `grounded-answers`. Weighing a body of studies: `literature-review`.

## Steps

1. **Collect per source.** For each fact the answer depends on (number, date, name, status, yes/no), note what every source says, with its title and date. Include your own memory as a source if it differs.
2. **Find the clashes.** Mark facts where sources differ. Check whether it is a real conflict or a difference of: date (기준일, 잠정 vs 확정), definition or unit (명 vs 가구, 억 vs 백만), scope (전국 vs 시도, 본예산 vs 추경), or rounding.
3. **Decide, with a reason.** Prefer, in order: the issuing body's own document over reports about it; the later 확정 figure over an earlier one; the source whose definition matches the question. If none of these settle it, do not pick one.
4. **Answer with the conflict visible.** Never merge values into one figure or report only one side silently.

## Output

Add a short table when any clash exists:

| 항목 | 출처 A (날짜) | 출처 B (날짜) | 차이 이유 | 채택 |
|---|---|---|---|---|

Then state the answer using the chosen value and one sentence on why, or say `출처 간 불일치, 확인 필요` and name what would settle it (e.g. the agency's final notice). If no clash was found, say `출처 간 불일치 없음` in one line.
