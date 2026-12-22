---
name: chart-reading
description: "Use when answering from a chart, graph, diagram or table image (그래프 수치 읽기, 캡처 표)."
---

# Chart reading

Ideas from two papers, written from scratch (no text reused): Wang, Xia, He, Chen, Liu, Zhu, Liang, Wu, Liu, Malladi, Chevalier, Arora, Chen, "CharXiv: Charting Gaps in Realistic Chart Understanding in Multimodal LLMs", NeurIPS 2024, arXiv:2406.18521; Rahmanzadehgervi, Bolton, Taesiri, Nguyen, "Vision language models are blind", 2024, arXiv:2407.06581. See `UPGRADES.md`.

What they found: on real charts the best models answered reasoning questions about half as well as people, and they fail at simple visual reading (counting crossings, telling whether marks touch, which item is circled) when marks are close or overlap — yet do nearly perfectly once the same marks are spread apart. The answer still comes out fluent and exact-sounding. So read the image in a checkable way and say how precise the reading is.

## When

The answer depends on values or relations read from an image: a chart or graph, a screenshot of a table, a scanned form, a diagram, a map legend. Not when the underlying data is available as text or a file.

## Steps

1. **Use the data, not the picture, if you can.** Ask for or look for the source (xlsx, csv, the report's 표, the notebook that drew it). In a coding session, check the repo for the data file first.
2. **Transcribe the frame before answering:** title, units, axis ranges and scale (linear/log, broken axis, does y start at 0), legend entries mapped to colours/markers, footnotes, source line. Most wrong answers come from a misread legend or axis, not a misread bar.
3. **Separate printed from estimated values.** Numbers printed on the chart are exact; anything read off gridlines is an estimate. Write estimates as ranges or with 약 (약 30~35%), never as 32.4%. Don't compare two values whose difference is smaller than your reading precision; say they look about equal.
4. **Zoom when marks are dense.** If a tool can run code, crop and enlarge the relevant region (Pillow: `img.crop(box).resize(...)`) and re-read; for counts, split the image into a grid and count per cell. Without tools, ask the user for a closer crop instead of guessing.
5. **Count and trace explicitly.** For "how many", "which is highest", "where do lines cross", list each item you counted with its label or position, so the user can check it.
6. **Re-read the question against the chart:** right series, right year, right panel of a multi-panel figure, right unit (천 명 vs 명, % vs %p).

## Output

Lead with the answer, then one line: `판독 근거: 표기값 a개, 눈금 추정 b개(±오차), 확대 재확인 여부`. If a key value is only an estimate, say so before anyone puts it in a 보고서.
