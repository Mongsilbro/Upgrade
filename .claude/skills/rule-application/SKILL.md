---
name: rule-application
description: "Use when deciding whether a case meets a rule's conditions (지원 대상, 요건 충족, 규정 해당 여부)."
---

<!--
Ideas only, no text reused. Written from scratch after:
- Blair-Stanek, Holzenberger, Van Durme, "Can GPT-3 Perform Statutory Reasoning?", ICAIL 2023, arXiv:2302.06100
- Guha et al., "LegalBench: A Collaboratively Built Benchmark for Measuring Legal Reasoning in LLMs", NeurIPS 2023 D&B, arXiv:2308.11462
- Truong, Baldwin, Verspoor, Cohn, "Language models are not naysayers", *SEM 2023, arXiv:2306.08189
- García-Ferrero et al., "This is not a Dataset: A Large Negation Benchmark", EMNLP 2023, arXiv:2310.15941
Findings used: models fail even simple synthetic statutes they could not have memorised;
rule-application is a distinct, weaker skill than recalling law; negation and exceptions
are read past.
-->

# Rule application

Use when the question is "does this case fall under this rule?": 지원 대상인지, 요건을 충족하는지, 감면·제외 대상인지, 규정 위반인지. Citing the article itself: `korean-law-citation`. Assumed rule may not exist or say that: `premise-check`.

## Steps

1. **Get the actual text.** Work from the rule as written (user-supplied or a checked source), not from memory of what such rules usually say. If you only have memory, say so and mark the verdict 잠정.
2. **Write the rule as a condition tree** before looking at the case. Number every leaf.
   - Join leaves with explicit **AND / OR**; keep the text's grouping ("A 및 B 중 하나" ≠ "A 및 B").
   - Pull out every **exception and proviso** as its own NOT branch: 다만, 단서, 제외한다, 그러하지 아니하다, unless, except.
   - Write each threshold as an operator: 이상 ≥, 초과 >, 이하 ≤, 미만 <, 부터/까지 inclusive. Note the reference date (신청일, 공고일, 기준일) and how age or periods are counted.
   - Follow cross-references (제○조제○항에 해당하는 자) and definitions into their own leaves.
3. **Evaluate each leaf** against the facts: ✓ / ✗ / 정보 없음, each with the fact used. Compute numbers and dates with code, not by eye.
4. **Combine.** Verdict is one of **해당 / 비해당 / 판단 보류**. Name the leaf or clause that decides it. Unknown leaves that could flip the result make it 판단 보류; list the facts needed.

## Output

```
조건
1. 거주: 공고일 현재 ○○시 주민등록 (AND)
2. 소득: 기준 중위소득 50% 이하 (AND)
3. 제외: 다만, 동일 사업 수혜자는 제외 (NOT)
판정
1 ✓ 주민등록 2023-05 전입
2 ✓ 48%
3 정보 없음 – 수혜 이력 미확인
결론: 판단 보류 (3번 확인 필요; 수혜 이력 없으면 해당)
```

A one-condition rule with a clear fact needs only a sentence, but still name the condition used.

## Red flags

- A verdict with no clause named.
- 이상/초과 or 이하/미만 treated as the same at the boundary.
- An exception or 단서 not appearing in the tree.
- Missing facts filled in with a "typical" applicant.
