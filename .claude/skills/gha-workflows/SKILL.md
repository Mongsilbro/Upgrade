---
name: gha-workflows
description: Use when writing or reviewing GitHub Actions workflows.
---

# GitHub Actions workflow check

Adapted in my own words from zizmorcore/zizmor `docs/audits.md` (the audit rule reference of the `zizmor` static analyser for GitHub Actions), MIT License, Copyright (c) 2024 William Woodruff. No text or code vendored; see `UPGRADES.md`.

Why: a workflow that runs green can still hand a fork's PR author shell access or a write token. Workflows written from memory usually inline `${{ github.event.* }}` into `run:`, leave `permissions:` unset, and pin actions to movable tags. This is CI-specific; for injection in ordinary code use `sink-check`, for whole-API review `api-security`.

## 1. Write it safe by default

- **Permissions.** `permissions: {}` (or `contents: read`) at workflow level; grant each job only what it uses, with a short comment on each non-read scope (`id-token: write # PyPI trusted publishing`).
- **Untrusted context never inline in code.** Anything an outsider can set (issue/PR title and body, comment body, branch name `github.head_ref`, commit messages, review text, `inputs.*` from public triggers) goes through `env:` and is read as `"$VAR"` in the shell, not `${{ ... }}` and not `${{ env.VAR }}` inside `run:` or `script:` (github-script).
- **Pin actions by full commit SHA with a version comment** (`uses: owner/repo@<40-hex> # v4.2.2`). Get the SHA from the source (`git ls-remote https://github.com/owner/repo refs/tags/v4.2.2`, then the `^{}` line if present). Never type a SHA from memory; if it cannot be looked up, keep the tag and say `SHA 미확인`. Same for container images: a tag other than `latest`, ideally `@sha256:`.
- **Checkout** with `persist-credentials: false` unless a later step pushes with git.
- **Secrets** by name only: no `toJSON(secrets)`, no `secrets: inherit` to reusable workflows, no JSON blobs split with `fromJSON(secrets.X).field` (the parts are not masked in logs), no hardcoded registry passwords. Put deploy secrets behind an `environment:` with protection rules.
- **Installs** via the lockfile (`npm ci`, `bundle install`, `pip install -r` with hashes), not ad-hoc `npm install foo` / `gem install foo` in `run:`.
- **Publishing** to PyPI, npm, RubyGems, crates.io: prefer OIDC trusted publishing over a stored API token; release jobs do not restore caches.
- Prefer `gh` CLI in a `run:` step over small third-party wrapper actions (release, comment, label, PR creation).

## 2. Triggers that run with the base repo's power

`pull_request_target`, `workflow_run`, and `issue_comment` run with base-repo secrets and a write token but can be started by outsiders. Default to `pull_request` / `workflow_call` / a label applied by a maintainer. If one must stay: never check out or build the PR's head code in it, never write outsider-controlled values into `$GITHUB_ENV` or `$GITHUB_PATH` (use `$GITHUB_OUTPUT`), restrict target branches, and do not treat "we don't run their code" as proof of safety (argument and env injection still work).

## 3. Conditions that look right but are not

- `if: github.actor == 'dependabot[bot]'` is spoofable (last actor, not PR author); use `github.event.pull_request.user.login`.
- `if: |` followed by `${{ false }}` is always true (trailing newline); write bare expressions or use `|-`.
- `contains('main develop', github.ref)` matches substrings; use `contains(fromJSON('["refs/heads/main","refs/heads/develop"]'), github.ref)` or `==`.
- `cond && '' || 'x'` returns `'x'` when cond is true, because `''` is falsy.

## 4. dependabot.yml

Add `cooldown: default-days: 7` to each updater; never `insecure-external-code-execution: allow`.

## 5. Check and report

Re-read the finished YAML against sections 1 to 4. If `zizmor` is already installed, run `zizmor --offline <file>` and fix or explain each finding; do not install tools without the user's say-so. End with one line:

`워크플로 점검: 권한 [최소/미설정], 외부 입력 인라인 N곳, 태그 고정 액션 N개(SHA 미확인 N), 위험 트리거 [없음/이름+사유]` and `zizmor: 결과 요약` or `zizmor: 미실행(이유)`.

When reviewing someone else's workflow, list findings with file:line, the attack in one sentence (who can trigger it, what they get), and the fix. Leave style-only items (missing `name:`, concurrency) out unless asked.
