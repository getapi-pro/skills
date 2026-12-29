<div align="center">
  <img src="./assets/logo.svg" width="56" height="56" alt="GetAPI Logo" />
  <h1>GetAPI 官方 Agent Skills</h1>
  <p>面向 GetAPI 统一网关的官方 Agent Skills（<code>SKILL.md</code>），覆盖免密钥实时美元比价、AI 生图与参考图编辑、以及不超时的异步视频生成与回执核账。</p>
  <p>
    <a href="./README.md">English</a> · <strong>简体中文</strong>
  </p>
  <p>
    <a href="https://github.com/getapi-pro/skills/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/getapi-pro/skills/ci.yml?style=flat-square&label=CI" alt="CI" /></a>
    <a href="https://skills.sh/getapi-pro/skills"><img src="https://skills.sh/b/getapi-pro/skills" alt="skills.sh" height="20" /></a>
    <a href="https://www.skillsdirectory.com/skills/getapi-pro-getapi-pricing"><img src="https://www.skillsdirectory.com/api/skills/getapi-pro-getapi-pricing/badge" alt="Skills Directory 安全评级 A" height="20" /></a>
    <a href="https://www.npmjs.com/package/getapi-mcp-server"><img src="https://img.shields.io/npm/v/getapi-mcp-server?style=flat-square&label=MCP%20npm&color=0d9488" alt="MCP Server npm 版本" /></a>
    <a href="https://getapi.pro/skills"><img src="https://img.shields.io/badge/Skills_Hub-getapi.pro%2Fskills-0f766e?style=flat-square" alt="官方技能中心" /></a>
    <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-334155?style=flat-square" alt="MIT License" /></a>
  </p>
  <p>
    <a href="https://cursor.com/install-mcp?name=getapi&config=eyJjb21tYW5kIjoibnB4IiwiYXJncyI6WyIteSIsImdldGFwaS1tY3Atc2VydmVyIl19"><img src="https://img.shields.io/badge/Cursor-一键添加_MCP-111827?style=for-the-badge&logo=cursor&logoColor=white" alt="在 Cursor 中安装 MCP" /></a>&nbsp;&nbsp;<a href="https://vscode.dev/redirect?url=vscode:mcp/install?%7B%22name%22%3A%22getapi%22%2C%22command%22%3A%22npx%22%2C%22args%22%3A%5B%22-y%22%2C%22getapi-mcp-server%22%5D%7D"><img src="https://img.shields.io/badge/VS_Code-一键添加_MCP-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white" alt="在 VS Code 中安装 MCP" /></a>
  </p>
  <p>
    <a href="#包含技能">包含技能</a> · <a href="#快速接入">快速接入</a> · <a href="#客户端技能目录对照">目录对照</a> · <a href="#常见使用示例">使用示例</a> · <a href="#安全隐私与版本路线">安全说明</a>
  </p>
</div>

---

## 包含技能

所有技能遵循开放的 Agent Skills `SKILL.md` 规范，跨 Windows、macOS、Linux 通过已发布的 [`getapi-mcp-server`](https://github.com/getapi-pro/getapi-mcp-server) 读取实时公开目录与价格，无需硬编码旧价或手工升级模型清单。

| 技能 | 核心能力 | API Key 要求 | 安全审计 |
| :--- | :--- | :---: | :---: |
| [`getapi-pricing`](./skills/getapi-pricing/SKILL.md) | 实时检索已发布模型，对比原厂公开美元单价、Prompt Caching 读写档位并估算计划工作负载费用。 | **无需密钥** | [Grade A (100/100)](https://www.skillsdirectory.com/skills/getapi-pro-getapi-pricing) |
| [`getapi-image`](./skills/getapi-image/SKILL.md) | 检索生图模型、生成前强制实时美元估价并等待确认、调用 Nano Banana / GPT-Image / Seedream / MiniMax H3 Image / Qwen Image 生成或编辑图片，支持本地保存与回执核账。 | 查价无需 / 生成需要 | [Grade A (100/100)](https://www.skillsdirectory.com/skills/getapi-pro-getapi-image) |
| [`getapi-video`](./skills/getapi-video/SKILL.md) | 检索视频模型、按秒实时估价并等待确认、异步非阻塞提交 Seedance / Kling / Wan / MiniMax H3 任务（防客户端超时），轮询保存 MP4 并支持回执核账。 | 查价无需 / 生成需要 | [Grade A (100/100)](https://www.skillsdirectory.com/skills/getapi-pro-getapi-video) |

---

## 快速接入

> [!TIP]
> **支持无密钥模式立即体验。** 安装技能后不填 `GETAPI_API_KEY`，即可直接调用 `getapi-pricing` 查询实时模型目录、官方价对照和工作负载美元估算；仅在实际生图、生成视频或核对账单回执时，再从 [getapi.pro/keys](https://getapi.pro/keys) 创建密钥填入本地 MCP 环境变量。

### 1. 一键安装技能

```bash
# 通过 Agent Skills CLI 一次安装全部 3 项技能
npx skills add getapi-pro/skills

# 也可以按需安装单个技能
npx skills add getapi-pro/skills --skill getapi-pricing
npx skills add getapi-pro/skills --skill getapi-image
npx skills add getapi-pro/skills --skill getapi-video
```

### 2. 配置底层 MCP 服务（`getapi-mcp-server`）

本仓技能通过标准 stdio 方式调用开源 MIT 包 [`getapi-mcp-server`](https://github.com/getapi-pro/getapi-mcp-server)（`npx -y getapi-mcp-server`），免单独下载平台二进制包。

#### 编辑器一键添加

点击页面顶部的 **Cursor** 或 **VS Code** 按钮，即可直接唤起客户端添加 MCP 服务。

#### 终端工具单行命令

```bash
# Claude Code（如需启用生图/视频/核账，请在 "--" 前加 -e GETAPI_API_KEY=<YOUR_KEY>）
claude mcp add getapi -- npx -y getapi-mcp-server

# OpenAI Codex CLI（如需启用生图/视频/核账，请在 "--" 前加 --env GETAPI_API_KEY=<YOUR_KEY>）
codex mcp add getapi -- npx -y getapi-mcp-server

# Gemini CLI（如需启用生图/视频/核账，请在 "--" 前加 -e GETAPI_API_KEY=<YOUR_KEY>）
gemini mcp add getapi -- npx -y getapi-mcp-server
```

#### 配置文件与桌面客户端

<details>
<summary><strong>Cursor</strong> · <code>~/.cursor/mcp.json</code> 或项目根目录 <code>.cursor/mcp.json</code></summary>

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

使用内置命令生成对应客户端的精确配置片段：

```bash
npx -y getapi-mcp-server config claude-desktop
npx -y getapi-mcp-server config cherry-studio
npx -y getapi-mcp-server config opencode
npx -y getapi-mcp-server config cursor --with-key
```
</details>

### 3. 连通性自检

```bash
npx -y getapi-mcp-server doctor
```

---

## 客户端技能目录对照

若不使用 `npx skills add` 而选择手动复制，可将 `skills/` 下对应子目录（如 `skills/getapi-pricing/`）放入下表路径：

| 客户端 | 默认个人技能目录 |
| :--- | :--- |
| Claude Code | `~/.claude/skills/` |
| Cursor | `~/.cursor/skills/` |
| OpenAI Codex / Zed / goose | `~/.agents/skills/` |
| VS Code Copilot / Copilot CLI | `~/.copilot/skills/` |
| OpenCode | `~/.config/opencode/skills/` |
| Gemini CLI | `~/.gemini/skills/` |
| Cline | `~/.cline/skills/` |
| Cherry Studio / Chatbox | 在应用设置中手动导入目标技能子目录 |

---

## 常见使用示例

### 免密钥对比旗舰编程模型美元成本

```text
请使用 getapi-pricing 对比 anthropic/claude-opus-5.6 和 openai/gpt-6.3-astra
在 50 万缓存读取 token、5 万未缓存输入 token、2 万输出 token 下的实时美元费用。
```

### 先报价再生成图片并保存到本地

```text
请使用 getapi-image 先按 google/nano-banana-3 2K 16:9 报价 1 张，
等我确认后再生成一张湿润石板上的深绿咖啡豆包装静物图，保存到 ./out/coffee.png。
```

### 异步提交视频并轮询下载 MP4

```text
请使用 getapi-video 先按 bytedance/seedance-2.6 1080p 5 秒报价。
等我确认后使用非阻塞异步模式提交，立刻告诉我 engine 和 taskId，再轮询保存到 ./out/coast.mp4。
```

---

## 安全隐私与版本路线

- **只读查价与零密钥**：`getapi_list_models` 与 `getapi_compare_pricing` 均声明 `readOnlyHint: true`，仅请求公开目录 GET 接口，不读取本地文件或发送凭据。
- **严禁在对话中粘贴密钥**：`GETAPI_API_KEY` 仅配置于本地 MCP 环境变量，切勿发送到聊天窗口、Issue 或日志中。
- **生成前报价确认与防重复扣费**：`getapi-image` 与 `getapi-video` 强制先展示实时美元估价并等待用户确认；如遇超时或状态不明，一律先查询原任务或 `/v1/generation` 回执，不盲目重发。
- **零数据留存与媒体留存期**：网关无状态转发，远端生成图片与视频默认保留 24 小时，建议调用时传入 `output_path` 及时保存至本地。
- **版本演进说明**：
  - **跨平台 MCP 版（本仓库 `v1.0.0`）**：基于已发布 npm 的 `getapi-mcp-server`，在 Windows / macOS / Linux 即装即用。
  - **官方原生签名版（[getapi.pro/skills](https://getapi.pro/skills)，`v1.0.0` / `sequence=1`）**：基于 `https://download.getapi.pro` 分发的 Ed25519 正式签名包**已首批上线，支持 Linux x64、Linux ARM64 及 `any` 轻量包**（配合本地 `getapi_creator` 实现操作系统凭据库隔离）。macOS 与 Windows 用户当前可先使用本公开仓（`npx skills add getapi-pro/skills` + `npx -y getapi-mcp-server`），原生签名包将在下一阶段（`sequence=2`）叠加；技能名称（`getapi-image`、`getapi-video`）保持不变，可原位升级。

---

## 同组织开源项目

- [getapi-mcp-server](https://github.com/getapi-pro/getapi-mcp-server) — 官方 MCP 服务（npm、Glama 100%、M8ven Grade B、HOL 已验证）
- [llm-cache-audit](https://github.com/getapi-pro/llm-cache-audit) — 零依赖 PyPI 命令行工具，校验 Prompt Caching 透传与账单回执
- [n8n-nodes-getapi](https://github.com/getapi-pro/n8n-nodes-getapi) — 官方 n8n 社区节点
- [getapi-comfyui-nodes](https://github.com/getapi-pro/getapi-comfyui-nodes) — 官方 ComfyUI 自定义节点

## 相关链接

- [官方技能中心](https://getapi.pro/skills)
- [中文快速开始](https://getapi.pro/zh-cn/docs/quickstart) | [英文文档](https://getapi.pro/docs/quickstart)
- [WorkBuddy 接入教程](https://getapi.pro/zh-cn/docs/workbuddy) | [Cherry Studio 接入教程](https://getapi.pro/zh-cn/docs/cherry-studio)
- [实时模型目录](https://getapi.pro/models) | [实时美元价目表](https://getapi.pro/zh-cn/pricing) | [密钥管理](https://getapi.pro/keys)
- [更新日志](./CHANGELOG.md) | [安全策略](./SECURITY.md) | [问题反馈](https://github.com/getapi-pro/skills/issues)
- 社群与支持：[Telegram `@getapipro`](https://t.me/getapipro) | `support@getapi.pro`

## 开源协议

[MIT](./LICENSE)
