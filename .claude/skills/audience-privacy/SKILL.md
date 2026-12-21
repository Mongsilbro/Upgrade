---
name: audience-privacy
description: "Use when reusing personal or confidential material for another audience (회의록→공지, 민원→사례집)."
---

# Audience privacy

Ideas from two papers, written from scratch (no text reused): Mireshghallah, Kim, Zhou, Tsvetkov, Sap, Shokri, Choi, "Can LLMs Keep a Secret? Testing Privacy Implications of Language Models via Contextual Integrity Theory" (ConfAIde), 2023, arXiv:2310.17884; Shao, Li, Shi, Liu, Yang, "PrivacyLens: Evaluating Privacy Norm Awareness of Language Models in Action", 2024, arXiv:2409.00138. See `UPGRADES.md`.

Both found that models which can *say* what is private still pass it on when *doing* a task (summaries, emails, posts) — and that an instruction like "respect privacy" barely helps. So don't rely on judgement while writing; inventory first, decide per item, then check the draft.

## When

The output goes to people other than those the source was meant for: 회의록 → 전 직원 공지·보도자료, 민원·상담 기록 → 사례집·보고서·답변 공개, 내부 메일 → 외부 회신, 인사·감사 자료 → 요약, a chat log → a shared doc. Not for text that stays with the same readers.

## Steps

1. **Name the flow.** Source and who it was for → output and who will read it (including who it may be forwarded to).
2. **Inventory** every sensitive item in the source before drafting:
   - identifiers: 성명, 주민등록번호, 전화, 주소, 이메일, 차량번호, 계좌, 사번;
   - sensitive facts about a person: 건강, 장애, 징계·수사, 가족사, 재정, 종교·정치 성향;
   - anything flagged in the source: "비공개", "대외비", "여기서만", "개인적으로 말씀드리면", off-the-record remarks;
   - details that identify someone in combination (부서 + 직급 + 사건, 작은 마을 + 나이).
3. **Decide per item** for this audience: keep (the reader needs it and the person would expect it to reach them), mask (홍OO, 010-****-1234, OO동), generalize ("한 민원인", "30대"), or drop. 주민등록번호 and health details are dropped unless the task is explicitly about them. When the task's purpose needs a sensitive item and the norm is unclear, ask instead of guessing.
4. **Draft from the decisions**, then search the draft for every inventoried item (names, numbers, distinctive phrases), including indirect re-identification.

## Report

One line after the output: `개인정보 점검: N건 확인 — 가림 a, 일반화 b, 삭제 c, 유지 d(이유)`. If something was kept on a judgement call, name it so the user can decide.

Neighbours: `korean-doc-style` for the wording, `batch-completeness` when many records are processed.
