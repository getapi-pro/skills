<div align="center">
  <img src="./assets/logo.svg" width="56" height="56" alt="GetAPI Logo" />
  <h1>GetAPI Agent Skills</h1>
  <p>Official Agent Skills (<code>SKILL.md</code>) for live USD pricing comparison, AI image generation and editing, and non-blocking async video workflows on GetAPI.</p>
  <p>
    <strong>English</strong> · <a href="./README.zh-CN.md">简体中文</a>
  </p>
  <p>
    <a href="https://github.com/getapi-pro/skills/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/getapi-pro/skills/ci.yml?style=flat-square&label=CI" alt="CI" /></a>
    <a href="https://skills.sh/getapi-pro/skills"><img src="https://skills.sh/b/getapi-pro/skills" alt="skills.sh" height="20" /></a>
    <a href="https://www.skillsdirectory.com/skills/getapi-pro-getapi-pricing"><img src="https://www.skillsdirectory.com/api/skills/getapi-pro-getapi-pricing/badge" alt="Skills Directory Security Grade A" height="20" /></a>
    <a href="https://www.npmjs.com/package/getapi-mcp-server"><img src="https://img.shields.io/npm/v/getapi-mcp-server?style=flat-square&label=MCP%20npm&color=0d9488" alt="MCP Server npm version" /></a>
    <a href="https://getapi.pro/skills"><img src="https://img.shields.io/badge/Skills_Hub-getapi.pro%2Fskills-0f766e?style=flat-square" alt="Official Skills Hub" /></a>
    <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-334155?style=flat-square" alt="MIT License" /></a>
  </p>
  <p>
    <a href="https://cursor.com/install-mcp?name=getapi&config=eyJjb21tYW5kIjoibnB4IiwiYXJncyI6WyIteSIsImdldGFwaS1tY3Atc2VydmVyIl19"><img src="https://img.shields.io/badge/Cursor-Add_MCP_Server-111827?style=for-the-badge&logo=cursor&logoColor=white" alt="Install MCP in Cursor" /></a>&nbsp;&nbsp;<a href="https://vscode.dev/redirect?url=vscode:mcp/install?%7B%22name%22%3A%22getapi%22%2C%22command%22%3A%22npx%22%2C%22args%22%3A%5B%22-y%22%2C%22getapi-mcp-server%22%5D%7D"><img src="https://img.shields.io/badge/VS_Code-Add_MCP_Server-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white" alt="Install MCP in VS Code" /></a>
  </p>
  <p>
    <a href="#included-skills">Included Skills</a> · <a href="#quick-start">Quick Start</a> · <a href="#client-skills-directory-reference">Client Directories</a> · <a href="#common-workflows">Workflows</a> · <a href="#security-privacy-and-release-roadmap">Security</a>
  </p>
</div>

---

## Included Skills

Each skill uses the open Agent Skills `SKILL.md` format and executes against live catalog data from [`getapi-mcp-server`](https://github.com/getapi-pro/getapi-mcp-server) across Windows, macOS, and Linux.

| Skill | Capabilities | API Key | Security Audit |
| :--- | :--- | :---: | :---: |
| [`getapi-pricing`](./skills/getapi-pricing/SKILL.md) | List live published models, compare USD rates against official vendor pricing, inspect prompt cache tiers, and estimate planned workload cost. | **Not required** | [Grade A (100/100)](https://www.skillsdirectory.com/skills/getapi-pro-getapi-pricing) |
| [`getapi-image`](./skills/getapi-image/SKILL.md) | Compare image models, show mandatory pre-flight USD estimates, generate or edit images (Nano Banana, GPT-Image, Seedream, MiniMax H3 Image, Qwen Image), save locally, and audit receipts. | Quote: No / Generate: Yes | [Grade A (100/100)](https://www.skillsdirectory.com/skills/getapi-pro-getapi-image) |
| [`getapi-video`](./skills/getapi-video/SKILL.md) | Compare video models, estimate duration-based USD cost, submit non-blocking async jobs (Seedance, Kling, Wan, MiniMax H3), poll and download MP4 output, and audit receipts. | Quote: No / Generate: Yes | [Grade A (100/100)](https://www.skillsdirectory.com/skills/getapi-pro-getapi-video) |

---

## Quick Start

> [!TIP]
> **Zero-key mode works immediately.** Install the skills and leave `GETAPI_API_KEY` empty to run `getapi-pricing` for live model discovery, official price comparison, and workload estimation. Add a key from [getapi.pro/keys](https://getapi.pro/keys) in your MCP environment configuration only when generating images or videos or auditing receipts.

### 1. Install the Skills

```bash
# Install all three skills via the Agent Skills CLI
npx skills add getapi-pro/skills

# Or install a single skill
npx skills add getapi-pro/skills --skill getapi-pricing
npx skills add getapi-pro/skills --skill getapi-image
npx skills add getapi-pro/skills --skill getapi-video
```

### 2. Enable the MCP Runtime (`getapi-mcp-server`)

These skills call the published MIT package [`getapi-mcp-server`](https://github.com/getapi-pro/getapi-mcp-server) over stdio via `npx -y getapi-mcp-server`.

#### One-Click Editor Setup

Click **Cursor** or **VS Code** at the top of this README to add the MCP server directly.

#### Terminal Clients

```bash
# Claude Code (add -e GETAPI_API_KEY=<YOUR_KEY> before "--" for media generation)
claude mcp add getapi -- npx -y getapi-mcp-server

# OpenAI Codex CLI (add --env GETAPI_API_KEY=<YOUR_KEY> before "--" for media generation)
codex mcp add getapi -- npx -y getapi-mcp-server

# Gemini CLI (add -e GETAPI_API_KEY=<YOUR_KEY> before "--" for media generation)
gemini mcp add getapi -- npx -y getapi-mcp-server
```

#### Config Files and Desktop Clients

<details>
<summary><strong>Cursor</strong> · <code>~/.cursor/mcp.json</code> or project <code>.cursor/mcp.json</code></summary>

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
</details>

<details>
<summary><strong>VS Code / GitHub Copilot</strong> · <code>.vscode/mcp.json</code></summary>

```json
{
  "servers": {
    "getapi": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "getapi-mcp-server"],
      "env": {
        "GETAPI_API_KEY": "${input:getapi_api_key}"
      }
    }
  }
}
```
</details>

<details>
<summary><strong>Windsurf</strong> · <code>~/.codeium/windsurf/mcp_config.json</code></summary>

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
</details>

<details>
<summary><strong>Cline / Roo Code</strong> · <code>cline_mcp_settings.json</code></summary>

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
</details>

<details>
<summary><strong>Claude Desktop / Cherry Studio / OpenCode / Zed / goose</strong></summary>

Print exact client-specific configuration snippets using the built-in helper:

```bash
npx -y getapi-mcp-server config claude-desktop
npx -y getapi-mcp-server config cherry-studio
npx -y getapi-mcp-server config opencode
npx -y getapi-mcp-server config cursor --with-key
```
</details>

### 3. Verify Connectivity

```bash
npx -y getapi-mcp-server doctor
```

---

## Client Skills Directory Reference

If you install manually instead of using `npx skills add`, copy the target folder from `skills/` (for example `skills/getapi-pricing/`) into your client's personal skills directory:

| Client | Default Personal Skills Directory |
| :--- | :--- |
| Claude Code | `~/.claude/skills/` |
| Cursor | `~/.cursor/skills/` |
| OpenAI Codex / Zed / goose | `~/.agents/skills/` |
| VS Code Copilot / Copilot CLI | `~/.copilot/skills/` |
| OpenCode | `~/.config/opencode/skills/` |
| Gemini CLI | `~/.gemini/skills/` |
| Cline | `~/.cline/skills/` |
| Cherry Studio / Chatbox | Import the skill subfolder from settings |

---

## Common Workflows

### Compare Live USD Coding Rates (No API Key)

```text
Use getapi-pricing to compare anthropic/claude-opus-5.6 and openai/gpt-6.3-astra
for 500k cached input tokens, 50k uncached input tokens, and 20k output tokens.
```

### Quote and Generate an Image

```text
Use getapi-image to quote 1 image at 2K 16:9 with google/nano-banana-3,
wait for my confirmation, then generate an editorial coffee bag photo saved to ./out/coffee.png.
```

### Submit Async Video and Download MP4

```text
Use getapi-video to quote 5 seconds at 1080p with bytedance/seedance-2.6.
After I confirm, submit non-blocking, report engine and taskId, then poll and save to ./out/coast.mp4.
```

---

## Security, Privacy, and Release Roadmap

- **Keyless catalog & pricing**: `getapi_list_models` and `getapi_compare_pricing` declare `readOnlyHint: true` and send only public catalog GET requests.
- **No secrets in chat**: Never paste `GETAPI_API_KEY` into prompts, issues, or logs. Configure it only in your local MCP environment variables.
- **Mandatory pre-flight quote & confirmation**: `getapi-image` and `getapi-video` always show live USD estimates before calling billable tools, and never retry blindly after timeouts.
- **Zero prompt data retention**: Stateless gateway forwarding with verifiable per-call receipts via `/v1/generation`. Remote generated images and MP4s expire after 24 hours by default, so pass `output_path` to save files locally.
- **Release roadmap**:
  - **Cross-platform MCP edition (this repository, `v1.0.0`)**: Standard `SKILL.md` skills powered by `getapi-mcp-server`, ready today on Windows, macOS, and Linux.
  - **Signed native edition ([getapi.pro/skills](https://getapi.pro/skills), `v1.0.0` / `sequence=1`)**: Ed25519-verified bundles distributed from `https://download.getapi.pro` are now live for **Linux x64, Linux ARM64, and `any` lightweight packages** (with OS keychain credential isolation via local `getapi_creator`). macOS and Windows users can use this repository (`npx skills add getapi-pro/skills` + `npx -y getapi-mcp-server`) today; signed macOS and Windows native bundles will follow in `sequence=2`. Skill names (`getapi-image` and `getapi-video`) remain identical for in-place upgrades.

---

## Related Open-Source Repositories

- [getapi-mcp-server](https://github.com/getapi-pro/getapi-mcp-server) — Official MCP server (npm, Glama 100%, M8ven Grade B, HOL Verified)
- [llm-cache-audit](https://github.com/getapi-pro/llm-cache-audit) — Zero-dependency PyPI CLI for Prompt Caching and receipt auditing
- [n8n-nodes-getapi](https://github.com/getapi-pro/n8n-nodes-getapi) — Official n8n community node
- [getapi-comfyui-nodes](https://github.com/getapi-pro/getapi-comfyui-nodes) — Official ComfyUI custom nodes

## Links

- [Official Skills Hub](https://getapi.pro/skills)
- [Quickstart & Documentation](https://getapi.pro/docs/quickstart)
- [WorkBuddy Setup Guide](https://getapi.pro/docs/workbuddy) | [Cherry Studio Setup Guide](https://getapi.pro/docs/cherry-studio)
- [Live Models](https://getapi.pro/models) | [USD Pricing](https://getapi.pro/pricing) | [API Keys](https://getapi.pro/keys)
- [Changelog](./CHANGELOG.md) | [Security Policy](./SECURITY.md) | [Issue Tracker](https://github.com/getapi-pro/skills/issues)
- Community: [Telegram `@getapipro`](https://t.me/getapipro) | `support@getapi.pro`

## License

[MIT](./LICENSE)
