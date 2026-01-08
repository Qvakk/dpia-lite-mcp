# DPIA MCP Lite

Lightweight MCP server for Data Protection Impact Assessment (DPIA) code analysis. No ML dependencies - uses pattern matching and static GDPR knowledge base.

## Features

- **6 DPIA Tools** - Complete toolkit for privacy compliance
- **No ML Dependencies** - Fast startup, small image (~200MB vs ~3GB)
- **Norwegian & English** - Full bilingual support
- **Datatilsynet Methodology** - Follows Norwegian DPA guidelines
- **GDPR Article 35 Compliant** - All required DPIA sections

## Tools

| Tool | Description |
|------|-------------|
| `analyze_codebase_for_dpia` | Scan code for personal data patterns, third-party services |
| `assess_processing_risk` | Calculate risk matrix (Likelihood x Severity x Sensitivity) |
| `check_gdpr_compliance` | Generate GDPR Article 35 compliance checklist |
| `generate_dpia_template` | Create full DPIA document template |
| `recommend_safeguards` | Get technical/organisational measure recommendations |
| `search_documentation` | Search GDPR articles and Datatilsynet guidance |

## Quick Start

### Docker HTTP Server (Recommended)

```bash
docker compose up -d
```

Server runs on `http://localhost:8020/mcp`

### Local HTTP Server

```bash
pip install -e .
python -m dpia_mcp_lite.server
```

### Local stdio (Alternative)

```bash
pip install -e .
TRANSPORT=stdio python -m dpia_mcp_lite.server
```

## MCP Configuration

### VS Code (mcp.json) - HTTP

```json
{
  "mcpServers": {
    "dpia-mcp-lite": {
      "url": "http://localhost:8020/mcp"
    }
  }
}
```

### Claude Desktop (stdio)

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

## Example Usage

### Analyze a codebase

```
Use the analyze_codebase_for_dpia tool to scan /path/to/project for personal data handling
```

### Assess risks

```
Use assess_processing_risk with these risks:
- Unauthorized access to user emails
- Data breach exposing health records
- Third-party analytics tracking without consent
```

### Generate DPIA

```
Generate a DPIA template for "Customer Portal" in Norwegian
```

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `TRANSPORT` | `http` | Transport mode: `http` or `stdio` |
| `HTTP_PORT` | `3000` | HTTP server port (internal, Docker maps to 8020) |

## Comparison with Full Version

| Feature | dpia-mcp-lite | dpia-codeassessment-mcp |
|---------|---------------|-------------------------|
| Image size | ~200MB | ~3GB |
| Build time | ~30 seconds | ~45 minutes |
| Search | Keyword | Semantic (ML) |
| Dependencies | 7 | 15+ |
| Tools | 6 | 7 |

## License

MIT
