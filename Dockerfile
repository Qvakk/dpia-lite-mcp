# syntax=docker/dockerfile:1
# DPIA MCP Lite Server — Python 3.12 slim, uv install, streamable HTTP.

# ============================================================================
# Builder stage - install dependencies with uv into an isolated venv
# ============================================================================
FROM python:3.12-slim AS builder

COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

WORKDIR /app

# Copy manifests first (cache-friendly layer ordering)
COPY pyproject.toml uv.lock* README.md ./
COPY src/ ./src/

RUN --mount=type=cache,target=/root/.cache/uv \
    uv venv /app/.venv && \
    uv pip install --no-cache .

# ============================================================================
# Production image - runtime only
# ============================================================================
FROM python:3.12-slim AS production

LABEL org.opencontainers.image.title="DPIA MCP Lite Server" \
      org.opencontainers.image.description="MCP server for Data Protection Impact Assessment with Norwegian, EU and international legal sources" \
      org.opencontainers.image.licenses="MIT"

# Security: non-root user with no login shell
RUN groupadd --gid 1001 appgroup && \
    useradd --uid 1001 --gid appgroup --no-create-home --shell /usr/sbin/nologin appuser

WORKDIR /app

# Copy the compiled venv from the builder
COPY --from=builder --chown=appuser:appgroup /app/.venv /app/.venv

# Vendor the source tree so `python -m dpia_mcp_lite.server` resolves
COPY --chown=appuser:appgroup src/ ./src/

# Organisation baseline - baked into the image, so a content change is a new
# image tag (same release train as code). Override at mount time by pointing
# DPIA_ORG_PROFILE at another JSON file.
COPY --chown=appuser:appgroup org-profile.json /app/org-profile.json

ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONPATH=/app/src \
    TRANSPORT=http \
    HTTP_HOST=0.0.0.0 \
    HTTP_PORT=8000

# Lock down venv permissions (read + execute, no write)
RUN chmod -R 550 /app/.venv

USER appuser:appgroup

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=10s --start-period=10s --retries=3 \
    CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=5)"]

CMD ["python", "-m", "dpia_mcp_lite.server"]
