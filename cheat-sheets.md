# Cheat Sheets

One-page reference for MCP configs, Astra 6.3 / Codex settings, context budgets, and agent debugging.

---

## 1. MCP Config Quick Reference

### Codex CLI (`~/.codex/config.toml`)
```toml
[mcp_servers.blender]
command = "uvx"
args = ["blender-mcp"]
startup_timeout_sec = 20
tool_timeout_sec = 120
```

### JSON Host (`mcp.json` for Cursor / Desktop hosts)
```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/workspace/project"]
    }
  }
}
```

### Transport Decision Rule
| Need | Use | Why |
|---|---|---|
| Local CLI, Blender, repo files | `stdio` | Zero network overhead, inherits local sandbox, sub-ms IPC |
| Shared team SaaS, cloud DB, multi-user | `Streamable HTTP` | Standard OAuth 2.1, load balancers, independent scaling |

---

## 2. GPT-6.3 Astra & Codex Settings

| Setting | Recommended Value | Why |
|---|---|---|
| Persistent mode | `enabled` with explicit wall-clock deadline | Prevents premature "shall I continue?" pauses on long builds |
| Verbosity | `low` | Cuts redundant narration tokens by 30–50% without dropping code quality |
| Rules file length | `< 25 lines` (goals + verification commands) | Long step-by-step checklists override model judgment and waste cached prefix space |
| Voice feedback | Pass raw `.m4a` / `.mp3` audio | Preserves tone and emphasis that plain transcripts strip out |
| Video bug reports | Clip to 10–20s segment + target FPS | Avoids burning 40k+ vision tokens on idle screen recordings |

---

## 3. Context Budget Rules

- **Tool output cap:** Truncate any single tool response to **4,000–8,000 chars** (keep head + tail + exit code).
- **Prefix stability:** Keep system prompt + tool definitions byte-identical across turns so prompt caching hits **> 80%**.
- **Compaction trigger:** Summarize or offload to a fresh subagent before context crosses **60% of max window**.
- **Quadratic growth check:** A 20-turn run that adds 2,500 tokens per turn reads `~525,000` cumulative input tokens, not `50,000`. Run `python3 calculators/token_cost_calc.py` before deploying a loop.

---

## 4. Production Guardrails Checklist

- [ ] Every loop has `max_steps`, `wall_clock_deadline`, and `max_cost_usd`.
- [ ] Every tool schema uses `additionalProperties: false` and explicit enums.
- [ ] Read tools auto-run; external writes (email, deploy, payment, delete) require explicit human approval.
- [ ] Identical failed tool calls (same tool + same args hash) are blocked after 2 attempts.
- [ ] Done criteria are machine-checked (unit tests, type check, HTTP 200, or schema validator).

---

## 5. Fast Debugging Checklist (When an Agent Stalls)

1. **Check the last 3 tool payloads.** Did a single giant stdout dump push the original goal out of effective attention?
2. **Check for retry loops.** Is the agent calling the same tool with identical arguments and getting the same 400/403 error?
3. **Check schema mismatches.** Did an optional parameter default to `null` when the server expected an omitted key?
4. **Check timeout layering.** Does the MCP server timeout exceed the host tool timeout? Always set `host_timeout > server_timeout + 5s`.
5. **Isolate the step.** Replay the failing tool call manually via CLI before blaming the model.
