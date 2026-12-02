---
name: translation-check
description: Use when translating a document between languages (영↔한) or checking a translation.
---

# Translation check

Sources (ideas only, no text reused): Guerreiro et al., *Hallucinations in Large Multilingual Translation Models*, TACL 2023 (arXiv:2303.16104); He et al., *Exploring Human-Like Translation Strategy with Large Language Models* (MAPS), TACL 2024 (arXiv:2305.04118); Briakou, Luo, Cherry, Freitag, *Translating Step-by-Step*, 2024 (arXiv:2409.06790).

Why: LLM translations read fluently, so their errors hide. The typical ones are omission (a clause or list item silently dropped), additions not in the source, changed numbers, dates, units or negations, softened or strengthened obligation (shall/may, 하여야 한다/할 수 있다), and the same term rendered differently in different places. Preparing before drafting and checking against the source afterwards both cut these errors.

For a sentence or two, just translate carefully. For anything longer, or anything official (공문, 법령, 계약, 보도자료, 논문 초록):

## 1. Prepare (before drafting)

- Note purpose, reader, and register (official, plain, academic). Ask only if it changes the output and cannot be inferred.
- Build a short glossary: key terms, proper nouns, organization and job titles, law names, defined terms. For Korean public bodies and laws, use the official English name if you can verify it; otherwise mark the rendering `(공식 명칭 미확인)`. Keep one rendering per term throughout.
- Flag source ambiguities instead of silently resolving them (see `ambiguity-check`).

## 2. Draft

- Translate segment by segment (paragraph or numbered item), keeping the source's structure, numbering, and list order.
- Do not add explanations, summaries, or softening. Translator notes go in brackets marked `[역주]`, only when the reader needs them.
- Keep obligation strength, tense, and hedges as they are.

## 3. Check against the source

Go through the source sentence by sentence and confirm in the draft:

- every sentence, clause, list item, and table cell is present, and nothing was added;
- every number, date, amount, unit, percentage, and name matches (compare them as a list, with a tool if there are many);
- negations and modal strength match;
- each glossary term is rendered the same way everywhere.

Fix what fails, then read the target once on its own for fluency (for Korean output, `korean-doc-style`).

## 4. Report

End with one line: `번역 점검: 원문 N문장 대조, 누락·추가 0, 수치 M개 일치, 용어 K개 고정, 미확인 J건` and list any unverified names or open ambiguities.
