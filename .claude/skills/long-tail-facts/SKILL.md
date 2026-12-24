---
name: long-tail-facts
description: "Use when stating details about obscure people, groups or works from memory."
---

# Long-Tail Facts

Ideas from Mallen, Asai, Zhong, Das, Khashabi, Hajishirzi, *When Not to Trust Language Models* (PopQA), ACL 2023 (arXiv:2212.10511); Kandpal, Deng, Roberts, Wallace, Raffel, *Large Language Models Struggle to Learn Long-Tail Knowledge*, ICML 2023 (arXiv:2211.08411); Manakul, Liusie, Gales, *SelfCheckGPT*, EMNLP 2023 (arXiv:2303.08896); Kalai, Nachum, Vempala, Zhang, *Why Language Models Hallucinate*, 2025 (arXiv:2509.04664). Written from scratch; no text reused. See `UPGRADES.md`.

Why: recall accuracy falls steeply with how rarely an entity appears on the web, and scale barely helps. For famous entities memory is reliable; for a small company, a local official, a minor paper, a 시·군 조례 or a niche product, the model still produces a fluent, specific answer, because guessing is rewarded over saying "I don't know". The tone does not change between the two cases, so the reader cannot tell them apart. Related: `dated-facts` (facts that expire), `grounded-answers` (facts from a supplied document), `korean-law-citation`, `literature-review` (citations).

## Steps

1. **List the specifics.** Before sending, pick out every name, date, number, title, affiliation, address, quote, URL or identifier stated from memory (not from a tool result or the user's material).
2. **Rate each by popularity.** Head: the entity is widely written about (a country, a major company, a famous person or work) and the detail is a commonly repeated one. Tail: anything else, including minor details of famous entities (a celebrity's second book's publisher, a ministry's sub-office phone number).
3. **Look up tail specifics if any tool can.** Use search, a connected source, or a file in the repository. Cite what you checked.
4. **Without a tool, test each tail specific.** Ask yourself the detail again from a different angle (e.g. "who founded X" and "what did Y found"; "year of X" and "what happened in that year"). If the two recalls disagree or one comes up empty, the specific is unknown.
5. **Write accordingly.**
   - Unknown: leave it out, or say "모름/기억으로 확인 불가" and give the next step to find it (where to look). Never fill the gap with a plausible guess, and never invent a URL, DOI, quote or document number.
   - Consistent but unchecked: keep it, tagged "(기억에 의존, 확인 필요)".
   - Head specifics need no tag.
6. **Report.** When step 2 found tail specifics, end with one line: `기억 의존 항목: N건 중 확인 M건, 미확인 K건, 제외 J건`.

## Done when

No unchecked tail specific appears untagged, no gap was filled with a guess, and the 기억 의존 line is present.
