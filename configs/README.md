# Ready-to-use MCP Configs

Five minimal, copy-paste configurations for common local and remote MCP servers. Every secret uses an environment variable placeholder.

| File | Host Format | Server | Notes |
|---|---|---|---|
| `blender-mcp.toml` | Codex CLI (`~/.codex/config.toml`) | Blender MCP | Includes extended tool timeout for heavy renders |
| `blender-mcp.json` | Cursor / Desktop JSON hosts | Blender MCP | Standard `uvx` stdio launch |
| `playwright-mcp.json` | Cursor / Desktop JSON hosts | Playwright MCP | Headless browser mode with isolated output dir |
| `github-mcp.json` | Cursor / Desktop JSON hosts | GitHub MCP | Uses `${GITHUB_PERSONAL_ACCESS_TOKEN}` env var |
| `filesystem-mcp.json` | Cursor / Desktop JSON hosts | Filesystem MCP | Scoped strictly to one workspace directory |

## Security reminders

1. Never paste real API keys or personal access tokens into committed JSON/TOML files.
2. Lock `filesystem-mcp.json` to a dedicated project folder—never mount `/` or `$HOME`.
3. Set explicit `tool_timeout_sec` values so hung servers do not stall overnight runs.
