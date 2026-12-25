---
name: safe-refactor
description: "Use when refactoring or porting code that must keep its behaviour (리팩터링, 언어 전환)."
---

# Refactor without changing behaviour

Ideas (not text) from: B. Liu, Y. Jiang, Y. Zhang, N. Niu, G. Li, H. Liu, "An Empirical Study on the Potential of LLMs in Automated Software Refactoring", 2024 (arXiv:2411.04444); J. Cordeiro, S. Noei, Y. Zou, "An Empirical Study on the Code Refactoring Capability of Large Language Models", 2024 (arXiv:2411.02320); R. Pan, A. R. Ibrahimzada, R. Krishna, D. Sankar, L. P. Wassi, M. Merler, B. Sobolev, R. Pavuluri, S. Sinha, R. Jabbarvand, "Lost in Translation: A Study of Bugs Introduced by Large Language Models while Translating Code", ICSE 2024 (arXiv:2308.03109). Written from scratch; see `UPGRADES.md`.

Why: in the first study about 7% of ChatGPT's and Gemini's refactorings were unsafe — they silently changed what the code does or broke the syntax — while reading as clean improvements. The second measured model refactorings by whether the project's unit tests still pass, and found that generating several candidates and keeping one that passes raised that rate markedly. A refactor is only safe if behaviour is checked by running something, not by rereading the diff.

## Steps

1. **Pin behaviour first.** Before editing, find what runs the code: existing tests, a CLI call, a sample input. If nothing covers the part you will touch, write a quick characterization check: call it on a handful of real and edge inputs (empty, None, error path) and save the outputs, exceptions and side effects (files written, calls made). Here the current behaviour is the oracle, bugs included; this is the opposite of `test-oracles`, which tests against the spec.
2. **Name the moves.** List the refactorings as small named steps (extract function, rename, inline, move, replace conditional…). Keep each step's diff reviewable on its own.
3. **Structure only.** Watch for the usual silent changes: default argument values, evaluation or side-effect order, short-circuiting, exception types and where they are caught, `None`/empty handling, integer vs float, mutation of shared objects, iteration order, log and error messages that someone may parse, public names and signatures.
4. **Re-run after each step** the check from step 1. A difference means revert that step or fix it; never update the saved outputs to match.
5. **Bugs found on the way** are reported, not fixed in the same change. If the user wants them fixed, do it as a separate step after the refactor passes, and say which outputs change.
6. **Report** in one line: `리팩터링: 단계 N개, 동작 확인 = <what was run> (입력 M개, 결과 동일)`, plus any intentional behaviour change listed separately. If nothing could be run, say so and mark the result unverified.

Prefer the editor's or language tool's automated rename/move where available over hand edits for wide renames. For a risky refactor of a public API or many call sites, run `change-impact` first.

## Porting to another language or framework

Translation (Python→Go, Java→Python, C→Rust, a framework major version) is a refactor where the compiler of the old code can no longer check you. In the Pan et al. study only 2.1–47.3% of model translations across C, C++, Go, Java and Python passed the original tests, and the failures fell into 15 kinds of bug, mostly code that looked right but meant something different in the target language.

1. **Keep the original runnable** and capture outputs from it on real and edge inputs, as in step 1 above. These are the oracle for the port.
2. **List the semantic gaps for the constructs this code actually uses** before translating, one line each with how the port handles it. Usual suspects: integer division and modulo of negatives, overflow and int width, float formatting and rounding mode, string indexing by byte vs character, string/byte encoding, sort stability and comparator contracts, map/dict iteration order, regex dialect, date parsing and timezone defaults, null/None/zero values, exceptions vs returned errors, mutable default and shared-reference semantics, library calls with no direct equivalent.
3. **Translate unit by unit** and run the same inputs through old and new side by side (a small driver that calls both and diffs the output). Compare exceptions/errors and side effects too, not just return values.
4. **A difference is a bug in the port** unless it is a deliberate change the user agreed to; list deliberate ones separately.
5. **Report**: `포팅: 입력 N개 — 일치 M, 차이 K` with each difference named, plus the gap list from step 2. If the original could not be run, say so and mark the port unverified.
