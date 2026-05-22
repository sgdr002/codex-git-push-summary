---
name: git-push-summary
description: Generate a concise push-ready summary from the current project's Git changes. Use when the user types "/git-push", asks for a git push summary, wants a summary of staged/unstaged/untracked changes, needs release-style bullets from the current diff, or wants to review local modifications before pushing or committing.
---

# Git Push Summary

## Overview

Generate a practical summary of the current Git working tree by inspecting status, staged changes, unstaged changes, and untracked files. Optimize the result for a human who wants to understand what changed before pushing.

## Workflow

1. Confirm the current directory is inside a Git worktree with `git rev-parse --show-toplevel`.
2. Collect change context with `scripts/collect_git_context.py` from this skill when Python is available.
3. If the script cannot run, collect equivalent context manually:
   - `git status --short --branch`
   - `git diff --stat`
   - `git diff --cached --stat`
   - `git diff --name-status`
   - `git diff --cached --name-status`
   - `git ls-files --others --exclude-standard`
4. Read targeted diffs for important files when the summary cannot be inferred from stats and names alone.
5. Produce a concise Chinese summary by default unless the user requests another language.

## Output Format

For `/git-push`, return these sections in Chinese by default:

- Change summary: 2-5 bullets grouped by user-visible behavior, architecture, tests, docs, config, or tooling.
- Files touched: concise file list grouped by area when useful.
- Notes: only include risks, missing tests, generated files, large untracked files, or unclear intent.
- Suggested commit message: one conventional-commit style subject, such as `feat: ...`, `fix: ...`, `chore: ...`, or `docs: ...`.

Keep the answer short. Do not paste full diffs unless the user asks. Do not push, commit, stage, or modify files unless the user explicitly asks.

## Script

Use `scripts/collect_git_context.py` to collect bounded Git context:

```bash
python path/to/git-push-summary/scripts/collect_git_context.py
```

Optional flags:

- `--max-diff-chars 30000`: cap combined diff text.
- `--include-diff`: include bounded patch snippets in addition to stats and names.

When the repo is large, prefer the default output first, then selectively inspect individual files with `git diff -- <path>` or `git diff --cached -- <path>`.
