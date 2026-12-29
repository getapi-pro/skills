# Changelog

All notable changes to `getapi-pro/skills` are documented in this file.

## [1.0.0] - 2026-12-30

### Added
- Initial MIT release of three Agent Skills powered by `getapi-mcp-server`:
  - `getapi-pricing`: keyless live catalog lookup, official USD price comparison, prompt cache tier inspection, and workload estimation.
  - `getapi-image`: pre-flight USD estimation, image generation and reference editing, local file saving, and `/v1/generation` receipt verification.
  - `getapi-video`: duration-based USD estimation, non-blocking async task submission, MP4 polling/download, and receipt auditing.
- Bilingual flagship documentation (`README.md` and `README.zh-CN.md`) aligned with sibling `getapi-pro` repositories, including brand logo, live `skills.sh` and Skills Directory Grade A badges, and one-click Cursor/VS Code MCP install buttons.
- Synced release documentation with live Ed25519-signed `v1.0.0` (`sequence=1`) launch on `https://getapi.pro/skills` and `https://download.getapi.pro` (Linux x64, Linux ARM64, and `any` lightweight bundles; macOS/Windows native signed bundles planned for `sequence=2`).
- `SECURITY.md`, `assets/logo.svg`, and automated CI validation workflow (`.github/workflows/ci.yml` + `scripts/validate_skills.py`).
