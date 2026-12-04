---
name: stats-check
description: "Use when analysing data or reading figures as an effect (도입 효과, 유의성, 상관)."
---

# Stats check

Ideas from Zhu, Du, Li, Luo, Tang, *Are Large Language Models Good Statisticians?* (StatQA), NeurIPS 2024 Datasets & Benchmarks (arXiv:2406.07815); Jin et al., *Can Large Language Models Infer Causation from Correlation?* (Corr2Cause), ICLR 2024 (arXiv:2306.05836); Jin et al., *CLadder: Assessing Causal Reasoning in Language Models*, NeurIPS 2023 (arXiv:2312.04350). Written from scratch; no text reused.

Why: in StatQA the strongest model picked an applicable test only about two times in three, and its typical error (unlike humans') was using a method whose conditions the data did not meet. In Corr2Cause seventeen models were near chance at telling which causal claims a set of correlations supports. So by default Claude reaches for a familiar test and words an association as an effect ("도입 후 민원이 줄었다" → "도입으로 민원이 줄었다").

Related: `compute-with-code` (do the arithmetic in code), `scoped-summaries` (someone else's study), `real-world-inputs` (field formats).

## Steps

1. **Write the data facts before choosing a method.** One short table: outcome and predictor variables with type (연속/순서/범주/비율), n per group, paired or independent, time structure (월별 추이? 같은 사람 반복?), how units were selected, missing values. Look at the data (summary, counts, a quick plot or histogram) rather than assume.
2. **Pick the method from those facts and say why.** One line per choice: "독립 두 집단, 순서형 5점 척도, n=18/22 → Mann-Whitney U (정규성 가정 불필요)". Check the conditions that would rule a method out: independence, expected cell counts for χ², heavy skew or outliers with small n, many comparisons (correct or say how many were run), before/after data with an underlying trend or seasonality.
3. **Run it in code**, not by hand. Report effect size with an interval and n, not only a p-value. "차이 없음" needs the interval: say whether it is narrow enough to rule out a meaningful effect or just too wide to tell.
4. **Tag every causal-sounding sentence** as `연관` or `인과`. Write `인과` only when the design supports it (random assignment, or a comparison group plus pre-trend check, regression discontinuity, etc.) and name that design. Otherwise use association wording and list the two or three most plausible alternatives: 동시에 바뀐 다른 정책, 계절·추세, 평균으로의 회귀, 대상 선정 차이, 집계 기준 변경, 역인과. Check for Simpson's paradox when groups differ in composition.
5. **If the data cannot answer the question**, say so and name what would (비교 집단, 도입 전 3년 추이, 무작위 배정).

## Done when

The reply contains the data-facts table, a reason for each method, effect size + interval + n for each result, and every claim tagged `연관`/`인과` with the design named for `인과`. End with `통계 점검: 방법 N개(조건 확인), 인과 주장 M개 중 설계 근거 있음 K개`.
