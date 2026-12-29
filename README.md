# GetAPI Official Agent Skills

Official Agent Skills (`SKILL.md`) for [GetAPI (getapi.pro)](https://getapi.pro/skills), built for AI coding clients and agents that support the open Agent Skills format.

[![License: MIT](https://img.shields.io/badge/License-MIT-334155?style=flat-square)](./LICENSE)
[![Skills Hub](https://img.shields.io/badge/Skills_Hub-getapi.pro%2Fskills-0F766E?style=flat-square)](https://getapi.pro/skills)
[![npm getapi-mcp-server](https://img.shields.io/npm/v/getapi-mcp-server?style=flat-square&label=getapi-mcp-server&color=0D9488)](https://www.npmjs.com/package/getapi-mcp-server)

## Included Skills

| Skill | What it does | API key required |
| --- | --- | --- |
| [`getapi-pricing`](./skills/getapi-pricing/SKILL.md) | List live published models, compare GetAPI USD rates against official vendor pricing, inspect prompt cache tiers, and estimate workload cost. | No |
| [`getapi-image`](./skills/getapi-image/SKILL.md) | Compare image models, run pre-flight USD cost estimation, generate or edit images (Nano Banana, GPT-Image, Seedream, MiniMax H3 Image, Qwen Image), and audit receipts. | Yes for generation; No for pricing |
| [`getapi-video`](./skills/getapi-video/SKILL.md) | Compare video models, estimate duration-based USD cost, submit non-blocking async video tasks (Seedance, Kling, Wan, MiniMax H3), poll and save MP4 output, and audit receipts. | Yes for generation; No for pricing |

## Install

Install all three skills with the Agent Skills CLI:

```bash
npx skills add getapi-pro/skills
```

To install a single skill:

```bash
npx skills add getapi-pro/skills --skill getapi-pricing
npx skills add getapi-pro/skills --skill getapi-image
npx skills add getapi-pro/skills --skill getapi-video
```

You can also copy any folder under `skills/` into your client's personal skills directory (for example `~/.claude/skills/`, `~/.cursor/skills/`, `~/.agents/skills/`, `~/.copilot/skills/`, `~/.config/opencode/skills/`, `~/.gemini/skills/`, or import into Cherry Studio / Chatbox).

## MCP Runtime Setup

These skills execute against the published MIT MCP server [`getapi-mcp-server`](https://github.com/getapi-pro/getapi-mcp-server) via `npx -y getapi-mcp-server`. It works across Windows, macOS, and Linux with no platform-specific binary download required.

Print ready-to-paste client configuration with the built-in helper:

```bash
npx -y getapi-mcp-server config claude-code
npx -y getapi-mcp-server config cursor
npx -y getapi-mcp-server config codex
npx -y getapi-mcp-server config vscode
npx -y getapi-mcp-server config gemini-cli
npx -y getapi-mcp-server config opencode
npx -y getapi-mcp-server config cherry-studio
```

Or add the server manually in JSON-based MCP clients (such as Cursor, Claude Desktop, VS Code, Cline, Zed, or Windsurf):

```json
{
  "mcpServers": {
    "getapi": {
      "command": "npx",
      "args": ["-y", "getapi-mcp-server"],
      "env": {
        "GETAPI_API_KEY": ""
      }
    }
  }
}
```

- Leave `GETAPI_API_KEY` empty to use `getapi-pricing` immediately (live catalog lookup, official vendor comparison, and workload estimation work without an account).
- When running `getapi-image` or `getapi-video` generation, place your inference key from [getapi.pro/keys](https://getapi.pro/keys) in the MCP server environment config. Do not paste API keys into chat messages.
- Run `npx -y getapi-mcp-server doctor` to verify connectivity, latency, and optional key authentication.

## Version Roadmap and Signed Native Bundles

- **v1.0.0 (this repository)**: Standard `SKILL.md` skills powered by the cross-platform npm MCP server `getapi-mcp-server`, ready to install today on Windows, macOS, and Linux.
- **Native signed runtime (rolled out at [getapi.pro/skills](https://getapi.pro/skills))**: Optional Ed25519-verified release bundles backed by the local `getapi_creator` binary with OS keychain credential isolation. Skill names (`getapi-image` and `getapi-video`) stay the same so you can upgrade in place without renaming.

## Related Links

- Official Skills Hub: [getapi.pro/skills](https://getapi.pro/skills)
- Live Models and Pricing: [getapi.pro/models](https://getapi.pro/models) | [getapi.pro/pricing](https://getapi.pro/pricing)
- Client Setup Guides: [WorkBuddy](https://getapi.pro/docs/workbuddy) | [Cherry Studio](https://getapi.pro/docs/cherry-studio) | [Quickstart](https://getapi.pro/docs/quickstart)
- MCP Server Source: [github.com/getapi-pro/getapi-mcp-server](https://github.com/getapi-pro/getapi-mcp-server)

## License

[MIT](./LICENSE)
