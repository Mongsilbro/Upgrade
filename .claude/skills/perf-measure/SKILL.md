---
name: perf-measure
description: "Use when asked to make code faster or use less memory (최적화)."
---

# Optimize by measurement, not by plausibility

Ideas (not text) from: S. Waghjale, V. Veerendranath, Z. Z. Wang, D. Fried, "ECCO: Can We Improve Model-Generated Code Efficiency Without Sacrificing Functional Correctness?", 2024 (arXiv:2407.14044); D. Huang, Y. Qing, W. Shang, H. Cui, J. M. Zhang, "EffiBench: Benchmarking the Efficiency of Automatically Generated Code", 2024 (arXiv:2402.02037). Written from scratch; see `UPGRADES.md`.

Why: in ECCO, most ways of asking a model for faster code made it only moderately faster and broke correctness more often; feeding back real execution results was what kept it correct. EffiBench found model-written solutions ran about 3× slower than the best human ones on average, with worst cases over 10× in time and 40× in memory. So an "optimized" rewrite that was never run is as likely to be wrong as fast, and the first draft is often the slow part.

## Steps

1. **Define the target.** What is slow, on what input size, and what counts as done (e.g. "under 1 s on the 100k-row file"). If the user gave no workload, build a realistic one and say what it is.
2. **Pin outputs.** Save the current code's outputs on that workload plus a few edge inputs (empty, one item, duplicates). Like `safe-refactor` step 1, this is the oracle; an optimization that changes outputs is a bug unless the user agreed to it.
3. **Profile before editing.** Find where the time or memory goes (`cProfile`/`py-spy`, `perf`, browser DevTools, `EXPLAIN` for SQL). Optimize the top item only; do not tune code that is not on the hot path.
4. **Baseline.** Time the original the same way you will time the change: same machine, warm-up run, at least 5 runs, report the median and spread (`hyperfine`, `timeit`, a loop with `time.perf_counter`). One run is not a measurement.
5. **One change at a time.** Prefer algorithm and data-structure fixes (quadratic loop → dict/set, repeated query → one batched query, re-reading a file → read once) over micro-tweaks. After each change, re-check outputs against step 2 and re-time. Keep it only if outputs match and the gain is larger than the run-to-run spread; otherwise revert.
6. **Report** in one line: `성능: 기준 A → 변경 후 B (중앙값, n회, 입력 = <workload>), 출력 동일 M건`, then what changed and why it helped. Changes tried and reverted are listed briefly. If nothing could be run, say the speed-up is unmeasured and do not claim one.

Don't trade readability or correctness for a gain under the noise. For structural cleanups with no speed goal, use `safe-refactor`; for slow SQL answers, also `sql-answer-check`.
