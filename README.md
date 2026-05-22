# Codex Git Push Summary

Codex plugin that adds `$git-push-summary` and `/git-push` style behavior for summarizing the current project's Git diff before pushing.

## Install

Add the marketplace to Codex:

```bash
codex plugin marketplace add sgdr/codex-git-push-summary
```

Or use the npm installer:

```bash
npx @sgdr/codex-git-push-summary add
```

Then open Codex `/plugins` and install **Git Push Summary**.

## Use

In a Git repo, ask Codex:

```text
/git-push
```

or:

```text
Use $git-push-summary to summarize this diff.
```

The skill reads staged, unstaged, and untracked changes, then returns:

- change summary
- files touched
- notes and risks
- suggested conventional commit message

It does not push, commit, stage, or modify files unless explicitly asked.

## Publish

1. Create a GitHub repo, for example `sgdr/codex-git-push-summary`.
2. Push this repository.
3. Publish the npm package:

```bash
npm publish --access public
```

If you use a different GitHub owner or npm scope, update these files first:

- `package.json`
- `bin/install.js`
- `plugins/git-push-summary/.codex-plugin/plugin.json`

## Structure

```text
.agents/plugins/marketplace.json
plugins/git-push-summary/.codex-plugin/plugin.json
plugins/git-push-summary/skills/git-push-summary/SKILL.md
plugins/git-push-summary/skills/git-push-summary/scripts/collect_git_context.py
```

