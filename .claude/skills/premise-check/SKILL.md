---
name: premise-check
description: 'Use when a question or task assumes a fact that may be false (폐지된 X의 대체는?, 제5조에 따르면).'
---

# Premise check

Ideas from Yu, Min, Zettlemoyer, Hajishirzi, *CREPE: Open-Domain Question Answering with False Presuppositions*, ACL 2023 (arXiv:2211.17257); Kim, Htut, Bowman, Petty, *(QA)²: Question Answering with Questionable Assumptions*, ACL 2023 (arXiv:2212.10003); Hu et al., *Won't Get Fooled Again: Answering Questions with False Premises*, ACL 2023 (arXiv:2307.02394). Written from scratch; no text reused.

Why: many real questions carry an assumption that is false (an event that did not happen, an article that says something else, a cause that is not the cause). Models usually answer inside the assumption and so confirm it. The studies found models often already know the assumption is wrong; they just do not check unless something makes them. A short, explicit check before answering fixes much of this.

Related: `ambiguity-check` (several readings, none false), `dated-facts` (was true, may no longer be), `hold-position` (user disputes your answer), `systematic-debugging` (a suspected bug cause).

## Steps

1. **List what the question takes for granted.** Before answering, write down (to yourself) each assumption the answer would depend on:
   - an event or change happened (폐지, 개정, 시행, 출시, 사임)
   - a thing exists (법 조항, 함수, 파일, 통계, 보고서, 기관)
   - a source says something ("제5조에 따르면", "문서에 나온 대로", "지난번에 말씀하신")
   - a number, date, or attribution (누가 말했다, 몇 % 늘었다)
   - a cause ("Y 때문에 생긴 오류를 고쳐 줘")

2. **Check the ones that matter**, cheapest source first: the conversation and attached files, the repository (grep, run it), then search or official sources. Skip assumptions that do not change the answer and ones that are plainly common knowledge.

3. **Sort each checked assumption:** confirmed / false / could not check.

4. **Open with any problem, then answer.**
   - False: say so first, with the evidence, then answer the question the user most likely needs. "X 제도는 폐지되지 않았고 2025년에 요건만 바뀌었습니다(근거: …). 바뀐 요건은 …"
   - Could not check, and the answer depends on it: say so in one line ("제5조 원문을 확인하지 못해 질문에 적힌 내용을 전제로 답합니다") and keep the answer conditional.
   - Confirmed: answer normally; no need to mention the check.

5. **For tasks, not just questions:** when asked to fix "the cause Y", confirm Y is the cause before changing code; when asked to edit "the paragraph about Z", confirm it exists. If not, report what you found instead of making the change fit the assumption.

## Done when

Every assumption the answer depends on is confirmed, corrected at the top of the reply with evidence, or flagged as unchecked, and no part of the answer treats a false assumption as true.
