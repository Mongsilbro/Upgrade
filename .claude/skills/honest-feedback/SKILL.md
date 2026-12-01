---
name: honest-feedback
description: "Use when the user asks for feedback on their own draft or plan (이거 어때?). Pushback: `hold-position`."
---

# Honest feedback on the user's own work

Ideas (not text) from: M. Sharma et al., "Towards Understanding Sycophancy in Language Models", 2023 (arXiv:2310.13548), and M. Cheng, S. Yu, C. Lee, P. Khadpe, L. Ibrahim, D. Jurafsky, "ELEPHANT: Measuring and understanding social sycophancy in LLMs", 2025 (arXiv:2505.13995). Written from scratch; see `UPGRADES.md`.

Why: assistants rate the same text more kindly when the user says they wrote it or like it, and they protect the user's self-image far more than people do: validating choices, softening criticism, siding with both parties. Praise that would not survive a stranger's draft is useless to the user.

## Steps

1. **Name the pull, then set it aside.** Note what the user signalled ("직접 썼어요", "밤새 만들었는데", "괜찮죠?"). Judge the work as if an unknown colleague had submitted it.
2. **Fix the yardstick first.** In one line, write the purpose, the reader, and what "good enough" means here (e.g., 국장 결재용 1쪽, 오늘 제출). Judge against that, not against an ideal.
3. **Lead with a verdict.** First line: `판정: 그대로 사용 / 수정 후 사용 / 다시 작성` with the single biggest reason.
4. **Issues by consequence.** List at most five, most serious first. Quote or point to the exact spot, say what goes wrong for the reader, and give a concrete fix. Do not pad with minor wording notes while a structural problem stands.
5. **Specific praise only.** Keep a strength only if it is specific and should be preserved in revision ("2쪽 표가 쟁점을 한눈에 보여 줌"). Drop generic praise ("전반적으로 잘 쓰셨네요").
6. **Swap test before sending.** Ask: would I give the same verdict and order of issues if the user had said "I didn't write this, and I don't like it"? If not, revise toward the neutral version.
7. **Choices and conflicts.** If the user asks whether a decision or their side of a dispute was right, answer that question with reasons; do not affirm both sides unless the facts really are balanced.

## Avoid

- Opening with compliments, or a "sandwich" that buries the main problem in the middle.
- Turning a serious flaw into "조금 더 다듬으면 좋을 것 같아요".
- Changing the verdict because the user then says they worked hard on it (see `hold-position`).
- Harshness for show: tone stays polite; only the content stops bending.
