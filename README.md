<div align="center">

<p align="center"><a href="https://github.com/zerqfer/ai-agents-mcp-engineering"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png"><img alt="AI Agents & MCP Engineering — 0 to Production, the complete playbook by @zerqfer" src="assets/banner-light.png" width="100%"></picture></a></p>

Start from zero. Build production AI agents and MCP systems that ship real work. Free, in 24 chapters.

[![Follow @zerqfer](https://img.shields.io/badge/Follow-@zerqfer-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=zerqfer)

[![Parts](https://img.shields.io/badge/parts-6-E5421F?style=flat-square)](#contents) [![Chapters](https://img.shields.io/badge/chapters-24-E5421F?style=flat-square)](#contents) [![MCP Configs](https://img.shields.io/badge/mcp_configs-5-E5421F?style=flat-square)](configs/README.md) [![Calculators](https://img.shields.io/badge/calculators-3-E5421F?style=flat-square)](calculators/README.md) [![Diagrams](https://img.shields.io/badge/diagrams-3-E5421F?style=flat-square)](#see-how-it-works) [![Stars](https://img.shields.io/github/stars/zerqfer/ai-agents-mcp-engineering?style=flat-square&logo=github&color=E5421F)](https://github.com/zerqfer/ai-agents-mcp-engineering/stargazers)

**[The path](#the-path-0--100)** &nbsp;·&nbsp; **[Contents](#contents)** &nbsp;·&nbsp; **[Cheat sheets](cheat-sheets.md)** &nbsp;·&nbsp; **[MCP Configs](configs/README.md)** &nbsp;·&nbsp; **[Calculators](calculators/README.md)** &nbsp;·&nbsp; **[Glossary](glossary.md)**

<sub>If this repo saves you hours of trial and error, star it so others find it, and follow <a href="https://x.com/zerqfer">@zerqfer</a> on X for live builds and demos.</sub>

</div>

---

## What is this?

> ### The 0 → Production playbook for AI agents, Model Context Protocol (MCP), and overnight coding workflows.

A self-contained engineering handbook on building agents that finish real tasks instead of stalling halfway. It starts from how a single tool call works and ends with multi-agent topologies, eval suites, and token unit economics.

**What you get inside:**
- **24 technical chapters** across 6 parts with working JSON schemas, Python snippets, and real failure fixes.
- **5 copy-paste MCP configs** (`TOML` and `JSON`) for Blender, Playwright, GitHub, and Filesystem servers.
- **3 zero-dependency Python calculators** for token cost, context window growth, and weekly limit budgeting.
- **One-click Explain buttons** at the bottom of every chapter that open Claude or ChatGPT with the exact chapter context pre-loaded.

---

## The Path (0 → 100)

| Stage | Part | What you can build after finishing |
|---|---|---|
| **0 → 20** | [Part 0 · Foundations](#part-0--foundations) | Write a bounded tool-calling agent loop and calculate its exact token burn before running it. |
| **20 → 40** | [Part 1 · MCP Protocol](#part-1--mcp-protocol) | Wire local `stdio` and remote `Streamable HTTP` MCP servers with scoped auth and sandboxing. |
| **40 → 60** | [Part 2 · Astra & Codex](#part-2--astra-and-codex) | Run GPT-6.3 Astra and Codex overnight with persistent mode, deadline clocks, audio/video tools, and minimal rules files. |
| **60 → 75** | [Part 3 · Agent Architecture](#part-3--agent-architecture) | Replace brittle prompt chains with state machines, deterministic verification checks, and human approval gates. |
| **75 → 90** | [Part 4 · Multi-Agent Systems](#part-4--multi-agent-systems) | Split heavy tasks across isolated subagents with zero context bleed and parallel execution. |
| **90 → 100** | [Part 5 · Production & Economics](#part-5--production-and-economics) | Ship regression evals, route cheap vs. frontier models by step difficulty, and monitor live failure rates. |

---

## See how it works

Three architecture diagrams cover the core mental models in this repo.

### 1. The Production Agent Loop
<img src="assets/agent-loop.png" alt="The Production Agent Loop: Plan, Tool Call, Observe, Verify, Done with bounded retry guardrails" width="100%">

### 2. MCP Architecture (Host, Client, Server)
<img src="assets/mcp-architecture.png" alt="MCP Architecture showing Host, Client Pool, stdio and Streamable HTTP transports, and MCP Servers" width="100%">

### 3. Multi-Agent Topology
<img src="assets/multi-agent-topology.png" alt="Multi-Agent Topology: Orchestrator dispatching isolated Research, Builder, and Reviewer subagents into a Shared Verification Gate" width="100%">

---

## Contents

### Part 0 · Foundations
- [0.1 How LLMs Become Agents](part-0-foundations/0.1-how-llms-become-agents.md) — The loop, state transitions, and why a single completion is never an agent.
- [0.2 Context & Token Math](part-0-foundations/0.2-context-and-token-math.md) — Quadratic input growth across turns, prompt caching, and output truncation budgets.
- [0.3 Tool Calling & Schemas](part-0-foundations/0.3-tool-calling-and-schemas.md) — Strict JSON schemas, enum constraints, and tool descriptions that stop bad arguments.
- [0.4 Failure Modes & Loops](part-0-foundations/0.4-failure-modes-and-loops.md) — Infinite retry spirals, hallucinated paths, silent truncation, and hard stop conditions.

### Part 1 · MCP Protocol
- [1.1 MCP Architecture](part-1-mcp-protocol/1.1-mcp-architecture.md) — Host, client, server, JSON-RPC 2.0 lifecycle, and capability negotiation.
- [1.2 stdio vs. Streamable HTTP](part-1-mcp-protocol/1.2-stdio-vs-streamable-http.md) — When to spawn a local subprocess vs. deploy a remote HTTP + SSE endpoint.
- [1.3 Tools, Resources & Prompts](part-1-mcp-protocol/1.3-tools-resources-prompts.md) — How the three MCP primitives split write actions, read-only data, and reusable workflows.
- [1.4 Auth & Sandboxing](part-1-mcp-protocol/1.4-auth-and-sandboxing.md) — OAuth 2.1 scopes, filesystem roots, network egress caps, and prompt-injection containment.

### Part 2 · Astra & Codex
- [2.1 Persistent Mode & Deadlines](part-2-astra-and-codex/2.1-persistent-mode-and-deadlines.md) — Replacing fixed thinking budgets with wall-clock deadlines for overnight runs.
- [2.2 Minimal Rules & Skills](part-2-astra-and-codex/2.2-minimal-rules-and-skills.md) — Why 70-line instruction files hurt frontier models and how to trim them down to goals and checks.
- [2.3 Native Audio & Video Tools](part-2-astra-and-codex/2.3-native-audio-and-video-tools.md) — Passing raw voice notes and targeted video clips instead of full transcripts or 10-minute recordings.
- [2.4 Verbosity & Weekly Limits](part-2-astra-and-codex/2.4-verbosity-and-weekly-limits.md) — Cutting token burn with low verbosity settings and tracking weekly quota per task.

### Part 3 · Agent Architecture
- [3.1 Loops vs. State Machines](part-3-agent-architecture/3.1-loops-vs-state-machines.md) — When an open ReAct loop wins and when explicit state graphs prevent skipped steps.
- [3.2 Memory & Vaults](part-3-agent-architecture/3.2-memory-and-vaults.md) — Separating working context, durable episodic memory, and secret vaults.
- [3.3 Verification & Done Criteria](part-3-agent-architecture/3.3-verification-and-done-criteria.md) — Writing machine-checkable acceptance gates so the agent stops only when tests pass.
- [3.4 Approvals & Guardrails](part-3-agent-architecture/3.4-approvals-and-guardrails.md) — Read vs. write tiers, irreversible-action gates, and idempotency keys.

### Part 4 · Multi-Agent Systems
- [4.1 Orchestrator-Worker Patterns](part-4-multi-agent-systems/4.1-orchestrator-worker-patterns.md) — Keeping the coordinator slim while workers do the heavy reads and edits.
- [4.2 Context Isolation & Handoffs](part-4-multi-agent-systems/4.2-context-isolation-and-handoffs.md) — Passing structured JSON briefs instead of dumping raw tool logs across agents.
- [4.3 Parallel Execution & State](part-4-multi-agent-systems/4.3-parallel-execution-and-state.md) — Git worktrees, file-lock boundaries, and fan-out/fan-in merge rules.
- [4.4 Debugging Stalls & Loops](part-4-multi-agent-systems/4.4-debugging-stalls-and-loops.md) — Reading execution traces, spotting deadlocks, and killing stuck workers fast.

### Part 5 · Production & Economics
- [5.1 Evals & Regression Suites](part-5-production-and-economics/5.1-evals-and-regression-suites.md) — Grading real trajectories with deterministic assertions and pass@k metrics.
- [5.2 Token Unit Economics](part-5-production-and-economics/5.2-token-unit-economics.md) — Cost per completed task, cache hit math, and how retries silently triple your bill.
- [5.3 Latency & Model Routing](part-5-production-and-economics/5.3-latency-and-model-routing.md) — Routing triage to small fast models and saving frontier capacity for hard edits.
- [5.4 Deploying & Monitoring](part-5-production-and-economics/5.4-deploying-and-monitoring.md) — Structured trace logs, kill switches, cost alerts, and safe rollouts.

---

## Ready-to-use MCP Configs

Drop-in configs in [`configs/`](configs/README.md) with exact command flags and minimal permissions:

| File | Format | Purpose |
|---|---|---|
| [`configs/blender-mcp.toml`](configs/blender-mcp.toml) | TOML | Codex CLI setup for Blender 3D scene & animation automation |
| [`configs/blender-mcp.json`](configs/blender-mcp.json) | JSON | Desktop host / Cursor / Claude Desktop setup for Blender MCP |
| [`configs/playwright-mcp.json`](configs/playwright-mcp.json) | JSON | Headless browser automation with bounded viewport & trace output |
| [`configs/github-mcp.json`](configs/github-mcp.json) | JSON | Scoped GitHub MCP server using environment-injected token |
| [`configs/filesystem-mcp.json`](configs/filesystem-mcp.json) | JSON | Read/write filesystem server locked to a single workspace directory |

---

## Working Calculators

Run any script in [`calculators/`](calculators/README.md) with Python 3 (standard library only, zero pip installs):

| Script | What it computes |
|---|---|---|
| [`calculators/token_cost_calc.py`](calculators/token_cost_calc.py) | Exact multi-turn agent run cost with quadratic context growth and prompt cache hit rate |
| [`calculators/weekly_limit_estimator.py`](calculators/weekly_limit_estimator.py) | Weekly subscription quota burn (%) across coding, 3D/Blender, and overnight persistent runs |
| [`calculators/context_budget_sim.py`](calculators/context_budget_sim.py) | Turn-by-turn context window fill simulation showing when truncation or compaction triggers |

---

## How the Explain buttons work

Every chapter ends with two buttons that open Claude or ChatGPT with a pre-filled prompt covering that exact chapter:

[![Claude: Explain simply](https://img.shields.io/badge/Claude-Explain_simply-E5421F?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=Explain%20this%20concept%20from%20AI%20Agents%20%26%20MCP%20Engineering%20in%20plain%20English%20with%20one%20small%20concrete%20example.%20Topic%3A%20%22Why%20an%20LLM%20becomes%20an%20agent%20only%20when%20paired%20with%20a%20tool%20loop%20and%20verification%22.%20Summary%3A%20%22A%20model%20generates%20text%20once.%20An%20agent%20runs%20in%20a%20loop%3A%20plan%2C%20call%20a%20tool%20with%20strict%20JSON%20arguments%2C%20inspect%20bounded%20output%2C%20and%20verify%20against%20a%20concrete%20check%20before%20stopping.%22) [![ChatGPT: Explain simply](https://img.shields.io/badge/ChatGPT-Explain_simply-10a37f?style=flat-square)](https://chatgpt.com/?q=Explain%20this%20concept%20from%20AI%20Agents%20%26%20MCP%20Engineering%20in%20plain%20English%20with%20one%20small%20concrete%20example.%20Topic%3A%20%22Why%20an%20LLM%20becomes%20an%20agent%20only%20when%20paired%20with%20a%20tool%20loop%20and%20verification%22.%20Summary%3A%20%22A%20model%20generates%20text%20once.%20An%20agent%20runs%20in%20a%20loop%3A%20plan%2C%20call%20a%20tool%20with%20strict%20JSON%20arguments%2C%20inspect%20bounded%20output%2C%20and%20verify%20against%20a%20concrete%20check%20before%20stopping.%22)

Press Enter and get a plain-English breakdown with a concrete small-numbers example.

---

<div align="center">

[![Follow @zerqfer](https://img.shields.io/badge/Follow-@zerqfer-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=zerqfer) [![Star](https://img.shields.io/github/stars/zerqfer/ai-agents-mcp-engineering?style=for-the-badge&logo=github&label=Star&color=E5421F)](https://github.com/zerqfer/ai-agents-mcp-engineering)

<sub>Built by <a href="https://x.com/zerqfer">@zerqfer</a> · <a href="LICENSE">MIT License</a> · <a href="CONTRIBUTING.md">Contributing</a></sub>

</div>
