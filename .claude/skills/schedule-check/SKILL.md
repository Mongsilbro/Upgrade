---
name: schedule-check
description: 'Use when making a schedule or timeline under date rules (추진일정, 회의 배정, 출장 일정).'
---

# Schedule check: generate, then verify with code

Related: `compute-with-code` (single date spans and D-day), `constraint-checklist` (format and wording rules), `writing-plans` (task breakdown for code).

Ideas from Xie et al., *TravelPlanner: A Benchmark for Real-World Planning with Language Agents*, ICML 2024 (arXiv:2402.01622); Zheng et al., *NATURAL PLAN: Benchmarking LLMs on Natural Language Planning*, 2024 (arXiv:2406.04520); Kambhampati et al., *LLMs Can't Plan, But Can Help Planning in LLM-Modulo Frameworks*, ICML 2024 (arXiv:2402.01817). Ideas only, no text reused.

Why: models write schedules that look right but break constraints. Best models solved about a third of trip-planning tasks with all information given, under 5% at ten cities, and GPT-4 met all constraints on 0.6% of travel plans; asking the model to check its own plan did not fix this. An external checker that tests each rule and feeds back the violations does.

## When it applies

Any output that places several items on dates or time slots under rules: 추진일정표, 단계별 로드맵, 회의·면접 시간 배정, 출장·행사 일정, 교대·당직표, 법정 기한 역산. One date with one rule goes to `compute-with-code` instead.

## Steps

1. **List hard constraints** as numbered lines, each testable: fixed dates, deadlines (법정 기한, 예산 마감), order (A 끝난 뒤 B), minimum gaps (공고 후 20일), durations, working days only, holidays, people's availability, room or budget capacity. Mark soft preferences separately. Ask only if a missing rule changes the result; otherwise state the assumption (e.g. 공휴일 목록 출처, 연도).
2. **Draft the schedule as data** (list of items with start, end, owner), not prose.
3. **Run a checker** (Python with `-I`, `datetime`): one test per hard constraint, printing every violation with the item and rule number. Holidays come from a stated list; if none is available, say 공휴일 미반영.
4. **Repair and rerun** until no hard violations remain. If none is possible, say which constraints conflict and offer the smallest relaxation (e.g. 기한 3일 연장 or 단계 병행) rather than quietly breaking one.
5. **Report** the table, then `일정 점검: 제약 N개, 위반 0` (or the remaining conflicts) and the assumptions used.
6. **No code tool**: check each constraint against each item by hand in a short table and tag the result `[미검산]`.

## Checks before sending

- Every date in the final table is the one the checker passed (re-copy, don't retype).
- Weekday names match dates; ranges are clear about inclusive ends.
- Soft preferences that were not met are named.
