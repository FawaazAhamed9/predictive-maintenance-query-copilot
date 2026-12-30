FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy

WORKDIR /app

RUN pip install --no-cache-dir uv==0.11.17

# Copy dependency metadata first so Docker can reuse this layer when source files change.
COPY pyproject.toml uv.lock README.md ./

# Install dependencies first so this layer can be reused when source files change.
RUN uv sync --dev --frozen --no-install-project

# Copy the application package and tests after dependency installation.
COPY src ./src
COPY tests ./tests

# Install the project after its source code is available.
RUN uv sync --dev --frozen

CMD ["uv", "run", "pytest", "-q"]
