#!/usr/bin/env node

const { spawnSync } = require("node:child_process");
const path = require("node:path");

const DEFAULT_SOURCE = "sgdr/codex-git-push-summary";

function printHelp() {
  console.log(`Usage:
  npx @sgdr/codex-git-push-summary add [marketplace-source]

Examples:
  npx @sgdr/codex-git-push-summary add
  npx @sgdr/codex-git-push-summary add sgdr/codex-git-push-summary
  npx @sgdr/codex-git-push-summary add https://github.com/sgdr/codex-git-push-summary.git
`);
}

function main() {
  const args = process.argv.slice(2);
  const command = args[0] || "add";

  if (command === "--help" || command === "-h" || command === "help") {
    printHelp();
    return 0;
  }

  if (command !== "add") {
    console.error(`Unknown command: ${command}`);
    printHelp();
    return 1;
  }

  const source = args[1] || process.env.CODEX_GIT_PUSH_SUMMARY_SOURCE || DEFAULT_SOURCE;
  const codexBin = process.platform === "win32" ? "codex.cmd" : "codex";
  const result = spawnSync(codexBin, ["plugin", "marketplace", "add", source], {
    stdio: "inherit",
    cwd: process.cwd(),
    shell: false,
  });

  if (result.error && result.error.code === "ENOENT") {
    console.error("Codex CLI was not found on PATH. Install or update Codex, then retry.");
    return 127;
  }

  if (result.error) {
    console.error(result.error.message);
    return 1;
  }

  if (result.status !== 0) {
    return result.status || 1;
  }

  console.log("");
  console.log("Installed marketplace source:", source);
  console.log("Open Codex /plugins and install Git Push Summary.");
  return 0;
}

process.exitCode = main();

