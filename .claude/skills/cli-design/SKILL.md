---
name: cli-design
description: Use when writing or reviewing a command-line tool or script that others will run.
---

# CLI design check

Adapted from [cli-guidelines/cli-guidelines](https://github.com/cli-guidelines/cli-guidelines) `content/_index.md` (Command Line Interface Guidelines, clig.dev, ★3.9k) by Aanand Prasad, Ben Firshman, Carl Tashian and Eva Parish, licensed CC BY-SA 4.0. Rewritten and condensed; this skill is therefore also under CC BY-SA 4.0.

Related: outside input reaching shell/SQL/paths is `sink-check`; names, dates and Unicode in input are `real-world-inputs`.

Applies to any program with flags or arguments that a person, a script, CI, or another agent will run. Skip for throwaway one-liners run once by you.

## 1. Check the draft against this list

Streams and exit codes
- Results (and anything machine-readable) go to stdout; progress, warnings and errors go to stderr.
- Exit 0 only on success; non-zero on every failure path, including caught exceptions and partial failure. Distinct codes for the main failure kinds if callers need them.

Help
- `-h`/`--help` works on the tool and every subcommand, anywhere on the line. `-h` means nothing else.
- Run with required arguments missing: short usage, one or two examples, and "see --help" (not a traceback).
- Help leads with examples of the common cases.
- A command that reads stdin, started with stdin on a terminal and nothing piped, prints usage instead of hanging.

Output
- Colour, spinners and progress bars only when that stream is a TTY; off when `NO_COLOR` is set and non-empty, `TERM=dumb`, or `--no-color`.
- Record-per-line output that `grep`/`awk` can use; add `--json` (or `--plain`) when the human view wraps or groups lines.
- After changing state, say what changed. `-q` silences the rest.
- Expected errors are rewritten as one plain sentence with the fix ("Can't write out.csv: permission denied. Try --output ~/out.csv."); tracebacks only for unexpected errors or with `--debug`.

Flags and input
- Every short flag has a long form; prefer flags over several positional args. Reuse standard names: `--all`, `--force`, `--dry-run`/`-n`, `--output`/`-o`, `--quiet`/`-q`, `--json`, `--version`, `--no-input`.
- Never prompt when stdin is not a TTY or `--no-input` is given: fail and name the flag to pass instead. Every prompted value can also be given as a flag.
- Destructive actions: confirm interactively, `--force` for scripts; bulk or remote changes get `--dry-run`; severe ones (delete a whole project) require typing the name or `--confirm=<name>`.
- Secrets come from a file (`--password-file`) or stdin, not a flag value or environment variable (they leak via `ps`, history and logs).
- `-` as a file name means stdin/stdout.
- Validate all input before doing any work.

Robustness
- Network calls have a timeout; print something before a slow step.
- Ctrl-C exits promptly; clean-up has its own timeout; re-running after an interruption is safe (idempotent or resumes).
- Config precedence: flags > environment > project file > user file (`$XDG_CONFIG_HOME`) > system.
- Don't silently write files the user didn't name (caches excepted), contact servers, or send usage data without opt-in.

Changing an existing CLI
- Flags, subcommands, env vars and `--json` fields are an interface: add rather than change; warn on a deprecated flag before removing it; no catch-all default subcommand, no prefix abbreviations.

## 2. Exercise it, don't just read it

Run the built tool (adjust names):

```sh
tool; echo "exit=$?"                         # no args: short usage, non-zero
tool --bogus; echo "exit=$?"                 # unknown flag: clear message, non-zero
tool <bad-input>; echo "exit=$?"             # failure path: non-zero, message on stderr
tool <good-input> 2>/dev/null | cat -v       # stdout only: no ^[ escapes, no progress text
tool <needs-prompt> </dev/null; echo "exit=$?"   # no hang: fails naming the flag
NO_COLOR=1 tool <good-input> | cat -v
tool <destructive> --dry-run                 # shows what would change, changes nothing
```

For Python, this pattern covers colour and prompts:

```python
import os, sys
def use_color(stream):  # call separately for stdout and stderr
    return stream.isatty() and not os.environ.get("NO_COLOR") and os.environ.get("TERM") != "dumb"
def can_prompt(args):
    return sys.stdin.isatty() and not args.no_input
```

## 3. Report

End with one line: `CLI 점검: 항목 N개 확인 — 통과 A, 수정 B, 해당 없음 C` and list each fix (`file:line`). Name anything left out on purpose (e.g. no `--json` because output is a single value).
