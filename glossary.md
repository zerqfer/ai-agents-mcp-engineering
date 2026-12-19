# Glossary

Plain-English definitions for the terms used across all 24 chapters.

| Term | Plain-English Definition |
|---|---|
| **Agent** | An LLM running inside a control loop that plans, calls tools, reads outputs, and verifies results until a stop condition is met. |
| **Approval Gate** | A pause before an irreversible or external write (sending mail, merging code, charging a card) where a human must approve the exact action. |
| **Capability Negotiation** | The initial MCP `initialize` handshake where client and server declare which primitives (tools, resources, prompts) they support. |
| **Compaction** | Replacing old turn history with a short structured summary so the context window stays fast and within budget. |
| **Context Bleed** | Noise from one subtask polluting another subtask's reasoning when both share the same conversation window. |
| **Context Window** | The maximum number of tokens (input + output) a model can hold in a single forward pass. |
| **Deadline Clock** | A wall-clock timestamp visible to the model in persistent mode so it paces work and wraps up before time runs out. |
| **Deterministic Verification** | Checking an agent's output with code (exit codes, tests, linters, JSON validators) instead of asking another LLM if it "looks good". |
| **Done Criteria** | Concrete, testable conditions that define task completion (e.g. build passes, endpoint returns 200, mobile viewport has zero overflow). |
| **Eval Suite** | A fixed set of real tasks and automated graders run after prompt, tool, or model changes to catch regressions. |
| **Guardrail** | Hard runtime enforcement (step cap, token cap, allowlist, sandbox) that holds even if the model ignores instructions. |
| **Idempotency Key** | A unique request ID passed to a write tool so retrying after a network timeout does not execute the action twice. |
| **JSON-RPC 2.0** | The lightweight request/response message format MCP uses over both `stdio` and `Streamable HTTP`. |
| **MCP Client** | The component inside the host that maintains a 1:1 protocol connection with one MCP server. |
| **MCP Host** | The user-facing application (Codex, IDE, desktop app, or backend service) that runs the LLM and manages MCP clients. |
| **MCP Prompt** | A server-defined reusable prompt template that users or hosts can invoke with arguments. |
| **MCP Resource** | Read-only data exposed by a server via a URI (like `file://` or `repo://`) for injecting context without side effects. |
| **MCP Server** | A lightweight process or HTTP service that exposes tools, resources, and prompts over MCP. |
| **MCP Tool** | A callable function exposed by an MCP server with a JSON Schema for inputs and structured output. |
| **Model Routing** | Sending simple classification or extraction turns to a cheap fast model while reserving frontier models for complex planning and edits. |
| **Orchestrator** | A slim coordinator agent that splits a large task, dispatches isolated subagents, and merges verified outputs. |
| **pass@k** | The probability that at least one of `k` independent agent runs solves a benchmark task cleanly. |
| **Persistent Mode** | An execution mode where the agent works autonomously toward a deadline clock without stopping every few turns to ask for permission to continue. |
| **Prefix Caching** | Reusing the KV cache for identical leading tokens (system prompt + tool schemas) across turns to cut latency and input cost by 50–90%. |
| **Prompt Injection** | Untrusted external text (webpages, emails, tool outputs) crafted to hijack an agent into running unauthorized tool calls. |
| **ReAct Loop** | The basic Reason → Act → Observe cycle used by general-purpose agents. |
| **Sandbox** | An isolated container, VM, or directory root that limits what files, processes, and network hosts an agent can touch. |
| **State Machine** | An explicit graph of allowed states and transitions that restricts which tools can run at each stage of a workflow. |
| **stdio Transport** | Running an MCP server as a local child process communicating over standard input and standard output. |
| **Streamable HTTP** | The remote MCP transport using HTTP POST for client messages and optional Server-Sent Events (SSE) for streaming responses. |
| **Subagent** | A worker agent spawned with a clean context window and scoped tool list to complete one bounded subtask. |
| **Tool Schema** | The JSON Schema contract defining a tool's name, parameter types, enums, and required fields. |
| **Trajectory** | The complete ordered log of thoughts, tool calls, tool outputs, and final result from one agent run. |
| **Verbosity** | A runtime setting controlling how much prose the model emits around tool calls and final answers. |
