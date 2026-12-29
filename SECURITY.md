# Security Policy

## Supported Versions

| Version | Supported |
| ------- | --------- |
| 1.0.x   | Yes       |

## Reporting a Vulnerability

If you discover a security issue or unsafe instruction pattern in `getapi-pro/skills`, please report it privately before opening a public issue:

- **Email**: [support@getapi.pro](mailto:support@getapi.pro)
- **Subject**: `[Security] getapi-pro/skills: <short summary>`

Please include the affected skill path, commit SHA, steps to reproduce, and potential impact.

## Response Timeline

- Initial acknowledgment within **48 hours**
- Status update and remediation plan within **5 business days**
- Coordinated fix and release notice once resolved

## Scope and Safe Operation

- Never commit or paste live `GETAPI_API_KEY` values into issues, pull requests, chat messages, or logs.
- `getapi-pricing` is read-only and requires no API key; `getapi-image` and `getapi-video` require explicit user confirmation after pre-flight USD estimation before invoking billable MCP tools.
- Remote generated media URLs expire after 24 hours by default; save outputs locally using `output_path`.
- All outbound API requests go over HTTPS (`https://api.getapi.pro` and `https://getapi.pro`).
