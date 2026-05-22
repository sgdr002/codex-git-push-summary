#!/usr/bin/env python3
"""Collect bounded Git working-tree context for push summaries."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


def run_git(args: list[str], cwd: Path) -> tuple[int, str, str]:
    proc = subprocess.run(
        ["git", *args],
        cwd=str(cwd),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return proc.returncode, proc.stdout.strip(), proc.stderr.strip()


def git_text(args: list[str], cwd: Path) -> str:
    code, stdout, stderr = run_git(args, cwd)
    if code != 0:
        return f"[git {' '.join(args)} failed]\n{stderr}".strip()
    return stdout


def truncate(text: str, limit: int) -> tuple[str, bool]:
    if len(text) <= limit:
        return text, False
    return text[:limit] + "\n[truncated]", True


def main() -> int:
    parser = argparse.ArgumentParser(description="Collect Git context for a push summary.")
    parser.add_argument("--max-diff-chars", type=int, default=30000)
    parser.add_argument("--include-diff", action="store_true")
    parser.add_argument("--cwd", default=".")
    args = parser.parse_args()

    cwd = Path(args.cwd).resolve()
    code, root, err = run_git(["rev-parse", "--show-toplevel"], cwd)
    if code != 0:
        print(json.dumps({"error": err or "Not inside a Git worktree."}, ensure_ascii=False, indent=2))
        return 1

    repo = Path(root)
    data: dict[str, object] = {
        "repo": str(repo),
        "branch_status": git_text(["status", "--short", "--branch"], repo),
        "unstaged_stat": git_text(["diff", "--stat"], repo),
        "staged_stat": git_text(["diff", "--cached", "--stat"], repo),
        "unstaged_name_status": git_text(["diff", "--name-status"], repo),
        "staged_name_status": git_text(["diff", "--cached", "--name-status"], repo),
        "untracked_files": git_text(["ls-files", "--others", "--exclude-standard"], repo),
    }

    if args.include_diff:
        unstaged = git_text(["diff", "--", "."], repo)
        staged = git_text(["diff", "--cached", "--", "."], repo)
        combined = json.dumps({"unstaged_diff": unstaged, "staged_diff": staged}, ensure_ascii=False)
        combined, truncated = truncate(combined, args.max_diff_chars)
        data["bounded_diff_json"] = combined
        data["diff_truncated"] = truncated

    print(json.dumps(data, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
