# ============================================================================
# Multi-stage Dockerfile para Clean Architecture API com Poetry
# ============================================================================
# 
# Stages:
#   - base: Configuration base with Python and Poetry
#   - builder: Dependencies installation
#   - production: Final optimized image for production
#   - development: Local development image
#
# Build:
#   docker build --target production -t locale-mapper-api:latest .
#   docker build --target development -t locale-mapper-api:dev .
#
# Run:
#   docker run -p 8000:8000 locale-mapper-api:latest
# ============================================================================

# ============================================================================
# STAGE 1: Base - Configuration Python e Poetry
# ============================================================================
FROM python:3.12-slim as base

LABEL maintainer="your.email@example.com"
LABEL description="Clean Architecture CRUD API with FastAPI and MongoDB"
LABEL version="1.0.0"

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONFAULTHANDLER=1 \
    PYTHONHASHSEED=random

ENV PIP_NO_CACHE_DIR=off \
    PIP_DISABLE_PIP_VERSION_CHECK=on \
    PIP_DEFAULT_TIMEOUT=100

ENV POETRY_VERSION=1.7.1 \
    POETRY_HOME="/opt/poetry" \
    POETRY_NO_INTERACTION=1 \
    POETRY_VIRTUALENVS_CREATE=false \
    POETRY_CACHE_DIR=/tmp/poetry_cache

ENV PATH="$POETRY_HOME/bin:$PATH"

WORKDIR /app


# ============================================================================
# STAGE 2: Builder - Instalação de dependências
# ============================================================================
FROM base as builder

RUN apt-get update && apt-get install --no-install-recommends -y \
    curl \
    build-essential \
    gcc \
    && rm -rf /var/lib/apt/lists/*

RUN curl -sSL https://install.python-poetry.org | python3 - && \
    chmod +x $POETRY_HOME/bin/poetry

COPY pyproject.toml poetry.lock ./

RUN mkdir -p $POETRY_CACHE_DIR

RUN poetry install --only main --no-root && \
    rm -rf $POETRY_CACHE_DIR


# ============================================================================
# STAGE 3: Production - Imagem final otimizada
# ============================================================================
FROM python:3.12-slim as production

COPY --from=builder /opt/poetry /opt/poetry
ENV PATH="/opt/poetry/bin:$PATH"

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    APP_ENV=production

RUN groupadd -r appuser && \
    useradd -r -g appuser -u 1000 -m -s /bin/bash appuser && \
    mkdir -p /app /app/logs && \
    chown -R appuser:appuser /app

WORKDIR /app

COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

COPY --chown=appuser:appuser pyproject.toml poetry.lock ./
COPY --chown=appuser:appuser src/ ./src/
COPY --chown=appuser:appuser main.py ./

RUN poetry install --only main

USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:8000/health', timeout=5)" || exit 1

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]


# ============================================================================
# STAGE 4: Development - Imagem para desenvolvimento
# ============================================================================
FROM base as development

# Instalar dependências do sistema
RUN apt-get update && apt-get install --no-install-recommends -y \
    curl \
    build-essential \
    gcc \
    git \
    vim \
    && rm -rf /var/lib/apt/lists/*

RUN curl -sSL https://install.python-poetry.org | python3 - && \
    chmod +x $POETRY_HOME/bin/poetry

ENV POETRY_VIRTUALENVS_CREATE=false

WORKDIR /app

COPY pyproject.toml poetry.lock ./

RUN poetry install --no-root

COPY . .

RUN poetry install

EXPOSE 8000

CMD ["uvicorn", "main:app", "--reload", "--host", "0.0.0.0", "--port", "8000"]


# ============================================================================
# STAGE 5: Test - Imagem para executar testes
# ============================================================================
FROM development as test

COPY tests/ ./tests/

CMD ["pytest", "tests/", "-v", "--cov=src", "--cov-report=html", "--cov-report=term"]


# ============================================================================
# NOTAS DE USO
# ============================================================================
#
# BUILD:
# ------
# # Production build
# docker build --target production -t locale-mapper-api:latest .
#
# # Development build
# docker build --target development -t locale-mapper-api:dev .
#
# # Build para testes
# docker build --target test -t locale-mapper-api:test .
#
#
# RUN:
# ----
# # Production
# docker run -d -p 8000:8000 \
#   -e MONGODB_URL=mongodb://mongodb:27017 \
#   -e DATABASE_NAME=clean_arch_db \
#   --name locale-mapper-api \
#   locale-mapper-api:latest
#
# # Development ()
# docker run -d -p 8000:8000 \
#   -v $(pwd)/src:/app/src \
#   -v $(pwd)/tests:/app/tests \
#   -e MONGODB_URL=mongodb://mongodb:27017 \
#   --name locale-mapper-api-dev \
#   locale-mapper-api:dev
#
# # Testes
# docker run --rm locale-mapper-api:test
# ============================================================================
