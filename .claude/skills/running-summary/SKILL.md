---
name: running-summary
description: "Use in every session (read CONTEXT.md first, update it after each task) and for handoffs."
---

# Running Summary

Original to this repository. The user prefers short chats that restart from a summary over one long chat (cheaper on usage).

## At the start of a session

- If `CONTEXT.md` exists at the repository root, read it first and work from it.
- Don't re-read files or history it already summarizes unless the task needs the detail.

## After each finished task

Update `CONTEXT.md` (create it if missing — in a repository other than this one, ask once before adding the file):

```
# 작업 요약 (CONTEXT)
## 목표            — what the user is ultimately after
## 사용자 결정사항  — choices and rules the user set, so they are never re-asked
## 현재 상태        — what exists and works now, with dates; pointers to files instead of copies
## 다음 할 일 / 열린 질문
```

- Overwrite stale lines; don't append a diary. Under 80 lines.
- Write it in the user's language (Korean for this user).
- No secrets, tokens, or personal data.
- Commit it with the task's other changes when the task is committed.

## When the chat gets long

After a large task, or when the conversation has grown long, update `CONTEXT.md` and suggest in one line that the user continue in a new chat ("CONTEXT.md 읽고 이어서 해줘") or run `/compact`. Don't repeat the suggestion every turn.

## When the user asks for a handoff

Merged here from the former `handoff` skill (adapted from [mattpocock/skills](https://github.com/mattpocock/skills) `skills/productivity/handoff`, MIT, © 2026 Matt Pocock).

For a fresh agent with no access to this conversation, write the same four sections plus:

- `다음 세션 목적` at the top: what the user said the next session is for (tailor the rest to it), or your best reading.
- `## 추천 스킬`: skills from `.claude/skills/` the next agent should use, and when.
- Link commits, files, PRs, specs and plans by path or URL; don't copy them in. Readable in a minute.

If the repository has `CONTEXT.md`, update that. Otherwise save the document outside the repository (scratch directory) and give the full path; commit it only if the user wants.
