FROM python:3.12-slim

WORKDIR /app

# Install dependencies
RUN pip install --no-cache-dir --upgrade pip "setuptools>=70.0"

# Copy project files
COPY pyproject.toml .
COPY src/ ./src/

# Install package
RUN pip install --no-cache-dir -e .

# Create non-root user
RUN useradd -m -u 1000 -s /bin/bash appuser && \
    chown -R appuser:appuser /app

# Environment
ENV PYTHONUNBUFFERED=1
ENV TRANSPORT=http
ENV HTTP_PORT=3000
# Set PUBLIC_URL to your external domain, e.g. https://dpia-lite.mcp.my-domain.com
ENV PUBLIC_URL=

EXPOSE 3000

USER appuser

HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import socket; s=socket.socket(); s.connect(('127.0.0.1', 3000)); s.close()" || exit 1

CMD ["python", "-m", "dpia_mcp_lite.server"]
