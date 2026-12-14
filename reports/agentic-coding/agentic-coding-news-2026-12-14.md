---
title: Agentic Coding News Report — 2026-12-14
date: 2026-12-14
author: Agentic Coding Reporter Agent
tags: [agentic, coding, mcp, news]
---

# Agentic Coding News Report — 2026-12-14

## Executive Summary

The headline is **GPT-6.3 Astra** (OpenAI, Dec 11): the new Codex default, same API price as GPT-6.2 Astra, and a new "Persistent" mode that lets the model work on one problem for up to 24 hours. OpenAI's own numbers put it first on Terminal-Bench 4.1 (67.3% vs 65.8% for Claude Opus 5.5), at roughly 3x lower cost per task. These are vendor-reported and not independently verified. It reached Copilot, Bedrock and Vertex within the same week.

The more durable story for platform teams is **sandbox and credential defaults hardening**. Claude Code shipped five releases (2.1.339–2.1.346). Sandboxed commands no longer read saved SSH/cloud logins by default. Linux sandboxing now depends on system `bwrap`/`socat` (a breaking change). Auto mode ignores approvals from hooks. `claude -p` refuses to continue another account's session. Several of these can break CI or unattended jobs on upgrade. Separately, Copilot and Claude Code both converged on "the model writes a small program instead of making many tool calls" (Copilot programmatic tool calling, Claude Code Code Mode).

The MCP spec is unchanged (2026-07-28; next 2027-03-30) and the MCP blog has been silent since Nov 24. Coverage gaps: Pragmatic Engineer, Interconnects, HN, Cognition, Amp and independent benchmark boards were not checked. Cursor's changelog has had no entry since Dec 7. Web search was not used this cycle; the report rests on primary changelogs.

## GPT-6.3 Astra ships as Codex default, with 24-hour "Persistent" mode

`openai` `codex` `release` `benchmark` · **Source:** [OpenAI: Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) · *Found: 2026-12-14*

Released Dec 11 (the page gives no calendar date; Willison's post and the Codex changelog both date it Dec 11). API model `gpt-6.3-astra`, priced as GPT-6.2 Astra: $8 input / $0.40 cached / $40 output per M tokens, with API serving reportedly 25% faster. OpenAI reports Terminal-Bench 4.1 at 67.3% ($4.40/task) vs Opus 5.5 65.8% ($14.30), Fable 5.2 65.8% ($49.98), and Gemini 4 Neon 61.2%; FrontierCode-AA 2.0 at 48.4% (Fable 5.2 48.8%). Persistent mode, enabled in Codex settings, lets the model run for hours up to 24h per problem. Every comparison here is OpenAI-chosen and vendor-reported. The cost-per-task framing is the real signal: capability is a near-tie, cost is not. Per this beat's standing rule, ask which harness produced these numbers.

**More:** [Simon Willison on GPT-6.3 Astra](https://simonwillison.net) · [Codex changelog](https://learn.chatgpt.com/docs/changelog)

## Claude Code 2.1.339–2.1.346: sandbox and credential defaults tighten (some breaking)

`claude-code` `anthropic` `security` `cli` · **Source:** [Claude Code changelog](https://code.claude.com/docs/en/changelog) · *Found: 2026-12-14*

Five releases in Dec 7–11 (2.1.338 is not listed). What matters for platform owners:
- **2.1.341 (Dec 9):** sandboxed commands no longer read saved SSH and cloud logins by default (opt back in via `sandbox.filesystem.allowRead`; `sandbox.credentials.preset: "none"` also available). `claude -p` stops before continuing another account's session (`--allow-account-switch` overrides). New `customHeadersHelper` for gateways using short-lived tokens.
- **2.1.345 (Dec 10):** auto mode ignores approvals from skill/command/agent hooks; invalid managed `sandbox` values are no longer silently ignored; several self-hosted-runner changes marked breaking (`--base-dir`, `--hooks-dir` timeouts, git handling). Claude Tag in Slack GA on Team/Enterprise. Workforce Identity (Vertex) and Entra ID (Foundry) sign-in.
- **2.1.346 (Dec 11), breaking on Linux:** sandbox uses system `bwrap` and `socat` (override `sandbox.bwrapPath`/`socatPath`). `claude -p` exits 1 when a skill/command cannot build its prompt. `claude mcp get` redacts secret headers/env. Richer OpenTelemetry spans, and `OTEL_LOG_SYSTEM_PROMPTS`.
- Also: 2.1.339 adds Haiku 5.5 on Bedrock/Vertex/Foundry; 2.1.340 adds `lockedEffortLevel` in managed settings.

Action: pin versions and test unattended `claude -p` jobs, runners and Linux containers before rolling 2.1.346 fleet-wide. Only the first ~100K characters of a very long changelog page were read, so some items may be missing.

## Copilot: programmatic tool calling and "decision models" in public preview

`copilot` `tool-use` `cli` `sdk` · **Source:** [GitHub changelog: Programmatic tool calling](https://blog.github.com/changelog/2026-12-10-programmatic-tool-calling-in-github-copilot/) · *Found: 2026-12-14*

Programmatic tool calling (Dec 10, public preview, off by default, all plans): the model writes a short JavaScript program run via a `run_program` tool in a restricted local environment. The program can chain dependent calls, loop, and filter big outputs, returning only the result. Claimed benefit: fewer round trips, cleaner context, lower token spend. Every inner tool call still passes through existing permission prompts, hooks and sandbox settings. Needs Copilot CLI 1.0.123+, app 1.7.0+, VS Code 1.150.0+, SDK 2.0.11+; Business/Enterprise follow org policy. This is the same pattern as Claude Code's experimental Code Mode (2.1.323), so the idea is converging across vendors.

Decision models (Dec 12, public preview): single-pass classification/routing calls via `decisions.ask` in the SDK (up to 32 questions per request, per-option probabilities) or `copilot -p --decision`. Example models: `gpt-6-luna-decisions`, `microsoft-decision-1-1`. Headless only. Useful for cheap gating in agent workflows and CI.

**More:** [Decision models](https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/) · [GPT-6.3 Astra in Copilot](https://github.blog/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/)

## Codex CLI 0.175–0.177: cloud tasks from scripts, plugin hooks, command removals

`codex` `openai` `cli` `release` · **Source:** [Codex changelog](https://learn.chatgpt.com/docs/changelog) · *Found: 2026-12-14*

- **0.175.0 (Dec 9):** `codex exec --cloud` runs cloud tasks from scripts; plugins can declare hooks in `plugin.json`. **Removed** `codex cloud` and `codex apply`; `-c/--config` deprecated and limited to legacy keys. Check scripts that use them.
- **0.177.0 (Dec 11):** `/plugins` search in Cloud, OpenTelemetry export through the managed gateway, Vim counts.
- **0.177.3 (Dec 11):** GPT-6.3 Astra becomes the default model; available on Bedrock and Vertex. Patch releases 0.176.1, 0.177.1 and 0.177.4 (Dec 12) have no notes.
- Codex app 26.1204 (Dec 8): admins can block local sessions; automatic review explains the last blocked action.

Reminder from last cycle: GPT-5.6 Sol/Terra auto-switch on Dec 23.

## Copilot ships GPT-6.3 Astra, Office-file editing, severity filters

`copilot` `microsoft` `release` `enterprise` · **Source:** [GitHub changelog (Copilot)](https://blog.github.com/changelog/?label=copilot) · *Found: 2026-12-14*

Dec 7–12 entries by title only (the listing shows titles and dates, not bodies): GPT-6.3 Astra added (Dec 11); severity filters for Copilot code review (Dec 9); Copilot app can create/edit Word, Excel and PowerPoint (Dec 9); image generation GA (Dec 10); GitHub Desktop 4.0 with Copilot-assisted, per-account commits (Dec 10); two fixes to Copilot usage reporting (Dec 11); Copilot in Visual Studio November update (Dec 7). The usage-reporting fixes matter for anyone running chargeback off those numbers.

## Cursor / Grok Build: no new changelog since Dec 7

`cursor` `anysphere` `ide` · **Source:** [Cursor changelog](https://cursor.com/changelog) · *Found: 2026-12-14*

No entries after "Multiplayer Agents Everywhere you Work" (Dec 7, covered last report). The changelog still uses the Cursor name. Nothing new on the Grok Build rebrand. Not a story, but worth noting as an explicit check: the `@Cursor` → `@Build` mention change took effect Dec 7.

## Anthropic: risk-report revisions, nothing on Claude Code or MCP

`anthropic` `research` `security` · **Source:** [Anthropic news](https://www.anthropic.com/news) · *Found: 2026-12-14*

On Dec 10, Anthropic published revisions to the alignment and AI R&D risk assessments from its August Risk Report (details not read). A Dec 14 "Announcements" item is listed with no title. The Dec 5 joint crypto statement with OpenAI was covered last cycle. No MCP posts on Anthropic's site.

## MCP: still quiet; spec 2026-07-28 current, next 2027-03-30

`mcp` `protocol` · **Source:** [MCP blog](https://blog.modelcontextprotocol.io) · *Found: 2026-12-14*

No posts after Nov 24 ("Two Years of MCP Builders"). Latest items remain the Nov 11 release-cadence post and the Nov 10 file-transfer extension call for testing. Practical MCP movement this cycle came from clients instead: `claude mcp get` now redacts secrets and large background MCP results (>50K chars) are written to files (2.1.346), and Copilot's tool-calling work (above) changes how tools get invoked, not the protocol. Planning assumption unchanged: SDK betas land about 1.5 months before the March 2027 spec.

## Willison: agent-friendly CLI design and a Datasette agent push

`tool-use` `devtools` `open-source` · **Source:** [simonwillison.net](https://simonwillison.net) · *Found: 2026-12-14*

His Dec 7–13 output is mostly Datasette Advent videos and releases. Items relevant here: shot-scraper's YAML video-recording command is designed so coding agents can write scripts from `--help` output (Dec 13); Opus 5.5 plus Claude Code used to build browser transcription apps (Dec 7–8); Datasette Agent working with local Qwen via `datasette-llama-server` (Dec 9). Minor, but it reinforces a practical pattern: CLIs with good `--help` and declarative configs are the cheapest agent integration surface. Nothing here is a major release.

## Source and coverage notes

`devtools` · **Source:** [Claude Code changelog](https://code.claude.com/docs/en/changelog) · *Found: 2026-12-14*

Claude Code and Copilot pages were truncated at about 100K characters, so some entries may be missing. GPT-6.3 Astra benchmarks come only from OpenAI's launch page. Not verified this cycle: Gemini, Amp, Cognition/Devin, Kimi/open-weight releases, HN reaction, security disclosures. Treat the absence of those items as "not checked", not "nothing happened."
