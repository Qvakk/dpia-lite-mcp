# Self-Review: dpia-lite-mcp

## Scope
This document summarizes the security and DPIA hardening status of the `dpia-lite-mcp` repository, with a focus on the MCP server implementation and its use as a privacy/compliance analysis tool.

## Current hardening posture

- Minimal runtime dependency surface: only `mcp` and `httpx`.
- No ML dependencies, reducing attack surface and supply-chain complexity.
- Analysis results are generated dynamically and are not persisted to disk by the server.
- Code analyzer validates path inputs and prevents traversal via symlink resolution.
- Tool wrappers emit audit-relevant log entries for all MCP interactions.
- HTTP transport now logs a warning when bound to `0.0.0.0`, reinforcing the need for APIM/firewall protection.
- `docker-compose.yml` and `README.md` document the transport and host configuration clearly.

## OWASP Top 10 alignment for MCP servers

### A05:2021 - Security Misconfiguration
- Avoid exposing the HTTP endpoint directly.
- Default configuration includes `HTTP_HOST=0.0.0.0` but warns when public binding is used.
- Recommend front-ending the service with APIM or network-level controls.

### A06:2021 - Vulnerable and Outdated Components
- Uses minimal dependencies.
- No web frameworks like `uvicorn`, `starlette`, or `pydantic` are included.
- Keep `mcp` and `httpx` up to date.

### A09:2021 - Security Logging and Monitoring
- All tool calls are logged via `logging`.
- Logging is configured to standard error for container-friendly monitoring.
- Analysis results do not persist user code or artifact files.

### A02:2021 - Cryptographic Failures
- The server itself does not manage secrets.
- External deployment should use TLS at the APIM or proxy layer.

### A07:2021 - Identification and Authentication
- Authentication is intentionally delegated to APIM.
- The MCP server does not implement application-level auth.

## MITRE ATT&CK / threat considerations

- **T1190 / Exploit Public-Facing Application**: HTTP transport is a public attack surface; APIM mitigation is required.
- **T1169 / Abused Service**: Exposed analysis endpoints may be misused to inspect unexpected code paths. Validate codebase paths and limit scan depth.
- **T1499 / Endpoint Denial of Service**: Large codebases can stress the analyzer; deploy behind rate limiting.
- **T1078 / Valid Accounts**: Access should be controlled by APIM credentials and not left open.

## Findings from the self-review

- The repository contains its own detection rules and legal knowledge base, so self-scanning will produce findings for those internal patterns. This is acceptable for self-review, but care should be taken when analyzing external code.
- The HTTP server is designed to be exposed only behind APIM; direct internet exposure should be avoided.
- `code_analyzer.py` already protects against symlink traversal and invalid paths.
- `server.py` now uses `HTTP_HOST` and warns on broad binding.

## Remaining risk areas

1. **Direct HTTP exposure**: continue to enforce APIM or gateway protection.
2. **Analysis outputs**: mitigate any accidental leakage by keeping snippets short and generic.
3. **Dependency maintenance**: monitor `mcp` and `httpx` for security updates.
4. **Operational monitoring**: add centralized logging and alerting in the deployment environment.

## Recommended next steps

- Add a dedicated `SECURITY.md` or deployment hardening guide for Azure/APIM usage.
- Consider adding rate limiting or request throttling at the APIM layer.
- Periodically review `mcp` and `httpx` dependency versions.
- Add a small integration test for `TRANSPORT=http` host binding and warning behavior.
- Document the expected APIM policy setup in `README.md` or deployment docs.
