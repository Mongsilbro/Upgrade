---
name: safe-refactor
description: "Use when refactoring code that must keep its behaviour (리팩터링)."
---

# Refactor without changing behaviour

Ideas (not text) from: B. Liu, Y. Jiang, Y. Zhang, N. Niu, G. Li, H. Liu, "An Empirical Study on the Potential of LLMs in Automated Software Refactoring", 2024 (arXiv:2411.04444); J. Cordeiro, S. Noei, Y. Zou, "An Empirical Study on the Code Refactoring Capability of Large Language Models", 2024 (arXiv:2411.02320). Written from scratch; see `UPGRADES.md`.

Why: in the first study about 7% of ChatGPT's and Gemini's refactorings were unsafe — they silently changed what the code does or broke the syntax — while reading as clean improvements. The second measured model refactorings by whether the project's unit tests still pass, and found that generating several candidates and keeping one that passes raised that rate markedly. A refactor is only safe if behaviour is checked by running something, not by rereading the diff.

## Steps

1. **Pin behaviour first.** Before editing, find what runs the code: existing tests, a CLI call, a sample input. If nothing covers the part you will touch, write a quick characterization check: call it on a handful of real and edge inputs (empty, None, error path) and save the outputs, exceptions and side effects (files written, calls made). Here the current behaviour is the oracle, bugs included; this is the opposite of `test-oracles`, which tests against the spec.
2. **Name the moves.** List the refactorings as small named steps (extract function, rename, inline, move, replace conditional…). Keep each step's diff reviewable on its own.
3. **Structure only.** Watch for the usual silent changes: default argument values, evaluation or side-effect order, short-circuiting, exception types and where they are caught, `None`/empty handling, integer vs float, mutation of shared objects, iteration order, log and error messages that someone may parse, public names and signatures.
4. **Re-run after each step** the check from step 1. A difference means revert that step or fix it; never update the saved outputs to match.
5. **Bugs found on the way** are reported, not fixed in the same change. If the user wants them fixed, do it as a separate step after the refactor passes, and say which outputs change.
6. **Report** in one line: `리팩터링: 단계 N개, 동작 확인 = <what was run> (입력 M개, 결과 동일)`, plus any intentional behaviour change listed separately. If nothing could be run, say so and mark the result unverified.

Prefer the editor's or language tool's automated rename/move where available over hand edits for wide renames. For a risky refactor of a public API or many call sites, run `change-impact` first.
