---
name: run-dont-trace
description: "Use when saying what given code outputs or does (이 코드 결과는?, does this regex match?)."
---

# Run it, don't trace it in your head

Related: `compute-with-code` (arithmetic on given figures), `systematic-debugging` (finding a bug's cause), `verification-before-completion` (claiming your own change works).

Ideas from Gu, Rozière, Leather, Solar-Lezama, Synnaeve, Wang, *CRUXEval: A Benchmark for Code Reasoning, Understanding and Execution*, ICML 2024 (arXiv:2401.03065); Chen, Pan, Hu, Li, Li, Xia, *Reasoning Runtime Behavior of a Program with LLM: How Far Are We?*, ICSE 2025 (arXiv:2403.16437). Written from scratch; no text reused.

Why: models that write code well still predict the output of short, simple functions wrongly a large share of the time, and often get the final answer right while the traced path is wrong. A mental trace reads as confident either way. Running the code removes the guess.

## When it applies

Any claim about what specific code *does*, when the code is in front of you:
- "What does this print / return?", "이 코드 결과가 뭐야?"
- "Does this regex match X?", "Is this sort stable here?", "What happens with an empty list / None / negative input?"
- Explaining why two snippets behave differently, or stating that a reported bug is or isn't real.

Not for: general concepts with no specific code, or code that can't run here (see step 4).

## Steps

1. **Cut a minimal runnable piece.** The function plus the exact input in question. Stub what is unavailable (network, database) only if the stub can't change the behaviour asked about; say what you stubbed.
2. **Run it** in the sandbox with the language and version the user uses, if known (string formatting, integer division, dict order, regex flavour differ by version). Untrusted code from the user's materials: run it in the scratchpad with no network or credentials touched.
3. **Answer from the observed output.** Quote it. If you also explain why, make the explanation agree with the run; if your trace disagreed with the run, the run wins, and say where the trace went wrong.
4. **Can't run it** (missing dependencies, hardware, side effects you must not trigger): say so, give the traced answer marked as untested, and name the step you are least sure of.
5. **Edge cases** the user didn't ask about but that change the answer (empty input, Unicode, off-by-one at bounds): run one or two and mention only those that differ.

## Signs you are skipping this

- "This will print…" with no run, when a run takes seconds.
- Walking through a loop iteration by iteration in prose.
- Saying a bug "can't happen" without executing the input that would trigger it.
