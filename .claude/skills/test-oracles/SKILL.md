---
name: test-oracles
description: 'Use when writing tests for code that already exists (테스트 추가, 커버리지 올리기).'
---

# Expected behaviour, not current behaviour

Ideas (not text) from: M. Konstantinou, R. Degiovanni, M. Papadakis, *Can we find bugs using LLM-generated oracles?* (earlier title: *Do LLMs generate test oracles that capture the actual or the expected program behaviour?*), 2024 (arXiv:2410.21136). Written from scratch; see `UPGRADES.md`.

Why: when a model writes tests after reading an implementation, its assertions mostly record what the code *does* today, not what it *should* do. Such tests pass on day one, lock existing bugs in, and only catch later changes. The study also found models are better at writing oracles than at judging whether a given oracle is right, so "the test passes" says little.

Related: `tdd` (writing the test first; its "tautological test" rule), `no-test-gaming` (changing tests to get green), `run-dont-trace` (finding out what code actually does).

## Steps

1. **Write the expected behaviour down before reading the function body.** Sources, best first: the user's words, spec or ticket, docstring/comments, public docs, function and parameter names, call sites, then domain rules (e.g. 윤년, 반올림 규칙, 경계값 이상/초과). List 3–8 cases: typical, boundary, empty/invalid, and one the user cares about.
2. **Fix each expected value independently of the code.** Use a literal worked out by hand or with a separate calculation, never by calling the function or copying its formula into the test.
3. **Tag the oracle of every assertion** in a comment or in the report: `spec` (quote or link), `derived` (how), or `current` (only observed from running the code, no independent source). Keep `current` assertions few, and name them as characterisation tests.
4. **Run the tests.** When a test fails because code and expectation disagree, do not edit the expected value to match. Re-check the expectation against its source; if it holds, report the case as a suspected bug (input, expected, actual, source). Fix the code only if the user asked for fixes. Mark the test `xfail`/skip-with-reason only if the user agrees.
5. **Ask instead of guessing** when the expected value cannot be derived (no spec, ambiguous name): one short question per case, or tag it `current` and say so.

## Report

End with one line:

`테스트 오라클: 단언 N개 — spec A, derived B, current C; 의심 버그 K건` and list each suspected bug as `입력 → 기대 / 실제 (근거)`.

## Done when

- [ ] Expected cases were written before the body was read, and each assertion has a `spec`/`derived`/`current` tag.
- [ ] No expected value was produced by running the code under test, except those tagged `current`.
- [ ] Every code-vs-expectation disagreement is reported as a suspected bug, not silently "fixed" in the test.

Pinning current behaviour before a refactor (bugs included): use `safe-refactor`.
