---
name: merge-conflicts
description: Use when resolving git merge or rebase conflicts.
---

# Resolving merge conflicts

Sources (ideas only, no text reused): Svyatkovskiy et al., *Program Merge Conflict Resolution via Neural Transformers* (MergeBERT), ESEC/FSE 2022, arXiv:2109.00084; Zhang, Su, Ye, Qian, *CONGRA: Benchmarking Automatic Conflict Resolution*, 2024, arXiv:2409.14121.

Why: a conflict is a three-way problem (base, ours, theirs), but default markers show only two sides, so the model guesses what each side *changed*. Most real resolutions fall into a few patterns, and difficulty rises when both sides edit the same logic. Textually clean merges can still break the build.

## Steps

1. **See the base.** Re-render conflicts with it: `git checkout --conflict=zdiff3 -- <file>` (or `diff3`). List conflicted files with `git diff --name-only --diff-filter=U`.
2. **Learn each side's intent** before editing: `git log --oneline --merge -- <file>` and the commit messages that touched the hunk. For rebase, remember "ours" is the branch being rebased onto.
3. **Classify every hunk** against the base, then apply one pattern:
   - only one side really changed it → take that side;
   - both made independent additions → keep both, in a deliberate order;
   - both changed the same logic → write a new version that does both intents; if the intents contradict, stop and ask the user.
   Never drop a side's change just to make markers go away.
4. **Check beyond the hunks.** Renamed or moved symbols, changed signatures, and new call sites on the other side may need edits in clean-merged files. Search for duplicate definitions and imports the merge created.
5. **Verify before `git add`.** `git diff --check` and `grep -rn '^<<<<<<<\|^>>>>>>>\|^=======$'` must be empty; build and run the tests that cover the touched files.
6. **Report** a short table: file / hunk, pattern used, intent kept from each side, anything left for the user.
