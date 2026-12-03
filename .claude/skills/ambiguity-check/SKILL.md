---
name: ambiguity-check
description: 'Use when a request has a term or scope with several plausible readings (작년 예산, 인구, 이번 달까지).'
---

# Ambiguity check

Ideas from Liu et al., *We're Afraid Language Models Aren't Modeling Ambiguity*, EMNLP 2023 (arXiv:2304.14399); Zhang et al., *CLAMBER: A Benchmark of Identifying and Clarifying Ambiguous Information Needs in Large Language Models*, ACL 2024 (arXiv:2405.12063); Min et al., *AmbigQA: Answering Ambiguous Open-domain Questions*, EMNLP 2020 (arXiv:2004.10645). Written from scratch; no text reused.

Why: ambiguous questions are common in real use, and models seldom notice them. They pick one reading and answer it fluently. Chain-of-thought and few-shot prompting made models more confident without making them much better at spotting ambiguity, and their clarifying questions were often vague or about the wrong thing. The fix is an explicit check before answering, not more reasoning.

Related: `premise-check` (an assumption that may be false), `requirement-recap` (requirements that change across turns), `constraint-checklist` (many explicit constraints), `grilling` (when the user asks to be questioned).

## Steps

1. **Scan the request before answering.** Look for these kinds of ambiguity:

   | Kind | Examples |
   |------|----------|
   | Term with several official meanings | 예산 (본예산 / 추경 포함 / 결산), 인구 (주민등록 / 외국인 포함 / 센서스), 직원 (정원 / 현원 / 무기계약 포함) |
   | Time reference | 작년 (회계연도 / 달력 연도 / 최근 12개월), 이번 달까지 (말일 / 마지막 영업일), 분기 |
   | Scope | "우리 시" vs. 본청만 / 사업소 포함, "전체 파일" vs. 이 폴더만 |
   | Reference | "그 표", "위 내용", "그 함수" when more than one fits |
   | Unit or basis | 건수 vs. 인원, 명목 vs. 실질, 세전 vs. 세후, %와 %p |
   | Goal | "정리해 줘": shorten, restructure, or fix errors? |

2. **Decide whether it matters.** For each candidate, ask: would the readings lead to different answers, numbers, or edits? If not, ignore it. Do not list ambiguities that change nothing.

3. **Choose how to handle each one that matters:**
   - **Ask** when a wrong guess is costly or hard to undo (sending, deleting, a figure going into a report) and the user can answer in a word. Ask one short question that names the readings and gives your recommended default: "작년 예산은 추경 포함 최종예산으로 볼까요, 본예산으로 볼까요? (추천: 최종예산)". Group several such points into one message, at most three.
   - **Answer under a stated reading** when the cost is low, the user is unlikely to be available, or the context makes one reading clearly more likely. Put it on the first line: `해석: 작년 = 2025 회계연도, 추경 포함 최종예산`.
   - **Answer each reading briefly** when there are only two readings and both answers are short.

4. **Say what would change.** When you answer under one reading, add one line on how the answer differs under the other ("본예산 기준이면 1,200억 원으로 80억 원 적음") when you know it, or say it was not checked.

5. **Don't invent ambiguity.** If the request, earlier turns, attached files, or repository conventions settle the meaning, use that and cite it ("CONTEXT.md에 회계연도 기준으로 적혀 있어 그대로 따름").

## Done when

The reply either asks one grouped question with recommended defaults, or opens with a `해석:` line for every ambiguity that would change the answer and notes what the other reading would give.
