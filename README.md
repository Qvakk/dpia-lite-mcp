# DPIA MCP Lite

Lightweight MCP server for Data Protection Impact Assessment (DPIA) code analysis with Norwegian legal sources. Built with MCP SDK 2.0+ (`MCPServer` with `@mcp.tool()` decorators). No ML dependencies — uses pattern matching and a static GDPR + Norwegian law knowledge base.

## Features

- **7 MCP Tools** — Complete toolkit for privacy compliance
- **4 MCP Resources** — Direct Lovdata/Nkom links for AI agents to open in browser
- **1 MCP Prompt** — Guided DPIA assessment workflow
- **No ML Dependencies** — Fast startup, small image (~200MB vs ~3GB)
- **Ephemeral analysis** — results are generated on demand and not persisted to disk
- **Norwegian & English** — Full bilingual support
- **Datatilsynet Methodology** — Follows Norwegian DPA guidelines
- **GDPR Article 35 Compliant** — All required DPIA sections
- **Norwegian Legal Sources** — Full personopplysningsloven text with Lovdata links, AI Act, e-handelsloven, sikkerhetsloven
- **AI/ML Compliance** — Detects AI patterns, LLM integrations, vector stores, automated decisions and high-risk AI

## Tools

| Tool | Description |
|------|-------------|
| `analyze_codebase_for_dpia` | Scan code for personal data patterns, AI/LLM services, third-party integrations |
| `assess_processing_risk` | Calculate risk matrix (Likelihood x Severity x Sensitivity) per Datatilsynet |
| `check_gdpr_compliance` | Generate GDPR Article 35 compliance checklist with Norwegian legal context |
| `generate_dpia_template` | Create full DPIA document template with AI/ML sections |
| `recommend_safeguards` | Get technical/organisational measure recommendations |
| `search_documentation` | Search GDPR articles, Datatilsynet guidance and Norwegian legal sources |
| `lookup_norwegian_law` | Look up specific legal provisions with direct Lovdata/Nkom links |

## Resources

AI agents can access these resources directly and open the URLs in a browser:

| Resource URI | Description |
|-------------|-------------|
| `legal://norway/overview` | Overview of all Norwegian legal sources with links |
| `legal://norway/personopplysningsloven` | Direct link to personopplysningsloven on Lovdata |
| `legal://norway/gdpr` | Direct link to GDPR in Norwegian law on Lovdata |
| `legal://eu/ai-act` | Nkom guidance page for the EU AI Act |

## Legal sources available

- **Personopplysningsloven** — `https://lovdata.no/dokument/NL/lov/2018-06-15-38` (full text with all §§)
- **GDPR (inkorporert)** — `https://lovdata.no/dokument/NL/lov/2018-06-15-38/KAPITTEL_gdpr`
- **EU AI Act / KI-forordningen** — `https://nkom.no/ki/regulering/generell-informasjon`
- **E-handelsloven** — `https://lovdata.no/dokument/NL/lov/2022-06-17-83`
- **Sikkerhetsloven** — `https://lovdata.no/dokument/NL/lov/2018-06-01-4`
- **Datatilsynet AI-veiledning** — Kunstig intelligens og personvern

## Quick Start

### Prerequisites

- Python 3.12+
- MCP SDK 2.0+ (`mcp>=2.0.0`)

### Install

```bash
pip install -e .
```

### Run (stdio — recommended for Claude Desktop, VS Code, etc.)

```bash
python -m dpia_mcp_lite.server
```

### Run (HTTP — for remote/network access)

```bash
TRANSPORT=http HTTP_PORT=3000 python -m dpia_mcp_lite.server
```

## MCP Configuration

### Claude Desktop / VS Code (stdio)

```json
{
  "mcpServers": {
    "dpia-mcp-lite": {
      "command": "python",
      "args": ["-m", "dpia_mcp_lite.server"]
    }
  }
}
```

### Remote HTTP

```json
{
  "mcpServers": {
    "dpia-mcp-lite": {
      "url": "http://localhost:3000/mcp"
    }
  }
}
```

## Example Usage

### Analyze a codebase for privacy risks

```
Analyze the codebase at /path/to/project for personal data handling.
Focus on AI data patterns and special categories.
```

### Look up Norwegian law with browser-accessible links

```
Look up personopplysningsloven § 2 to check the territorial scope.
Then open the Lovdata link in the browser.
```

### Search for AI compliance guidance

```
Search documentation for "AI Act high-risk requirements"
Search documentation for "automatiserte beslutninger GDPR art 22"
```

### Full DPIA workflow (use the prompt)

```
Run the dpia-assessment prompt for "Customer Portal" in Norwegian
```

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `TRANSPORT` | `stdio` | Transport mode: `stdio` or `http` |
| `HTTP_HOST` | `0.0.0.0` | HTTP host binding when `TRANSPORT=http` |
| `HTTP_PORT` | `3000` | HTTP server port (only when `TRANSPORT=http`) |
| `PUBLIC_URL` | `` | Optional public endpoint URL for APIM or reverse proxy |

## Security and deployment hardening

This MCP server is designed to be run behind a protected endpoint such as API Management, gateway, or private network.

- Prefer `APIM` or another front-end proxy for authentication, rate limiting, and threat protection.
- Do not expose the HTTP endpoint directly to the public internet without additional controls.
- The service is built with minimal runtime dependencies to reduce component attack surface.
- Logs are emitted to stderr for integration with container logging and centralized monitoring.
- No code analysis artifacts are persisted to disk; all analysis is generated on demand.

For the self-review and hardening rationale, see `SELF_REVIEW.md`.

## Dependencies

Only 2 runtime dependencies:

- `mcp>=2.0.0` — MCP SDK 2.0+ (includes `httpx` transitively)
- `httpx>=0.28.1` — HTTP client

No `pydantic`, `starlette`, `uvicorn`, or `sse-starlette` needed — the MCP SDK 2.0 handles all transport internally.

## Comparison

| Feature | dpia-mcp-lite | dpia-codeassessment-mcp |
|---------|---------------|-------------------------|
| Image size | ~200MB | ~3GB |
| Build time | ~30 seconds | ~45 minutes |
| Search | Keyword (GDPR + Norwegian law + AI) | Semantic (ML) |
| Runtime dependencies | 2 | 15+ |
| Tools | 7 | 7 |
| Resources | 4 | 0 |
| Norwegian legal sources | Yes (Lovdata links) | No |
| AI/ML pattern detection | Yes | Limited |
| MCP SDK version | 2.0+ | 1.x |

## License

MIT
