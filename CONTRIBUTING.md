# Contributing

Contributions that add concrete benchmarks, working MCP configs, or bug fixes to chapters and calculators are welcome.

## Standards for pull requests

1. **Concrete over abstract.** Every new section needs a working code snippet, JSON/TOML config, or real numbers. Cut filler paragraphs.
2. **Test every script.** Run `python3 calculators/<script>.py` before opening a PR and confirm exit code `0`.
3. **No hardcoded secrets.** Use `${ENV_VAR}` placeholders in every MCP config.
4. **Keep chapters tight.** Target 60–110 lines per chapter so readers can finish one in five minutes and apply it immediately.

## How to submit

1. Fork `zerqfer/ai-agents-mcp-engineering`.
2. Create a branch named `fix/<short-topic>` or `add/<short-topic>`.
3. Open a pull request describing what broke or what you added and how you verified it.
