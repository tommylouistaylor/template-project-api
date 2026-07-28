##########
# Base
##########
FROM fedora:44 AS base

RUN dnf update -y && \
    dnf install -y python3 make && \
    dnf clean all && \
    rm -rf /var/cache/dnf

WORKDIR "/"

COPY app app
COPY static static
COPY Makefile Makefile

# get version from tag passed as build-arg via CI
ARG DOCKER_TAG
ENV DOCKER_TAG=$DOCKER_TAG

ARG _KEYFILE=/certs/certificate.key
ARG _CERTFILE=/certs/certificate.crt
ARG _TIMEOUT=180
ARG _WORKERS=1

ENV KEYFILE=${_KEYFILE}
ENV CERTFILE=${_CERTFILE}
ENV TIMEOUT=${_TIMEOUT}
ENV WORKERS=${_WORKERS}

ENV UV_LINK_MODE=copy
ENV UV_SYSTEM_PYTHON=1
ENV UV_PROJECT_ENVIRONMENT=/usr

ENTRYPOINT ["make"]

##########
# Dev image
##########
FROM base AS dev

# install dependencies
COPY pyproject.toml .
RUN --mount=from=ghcr.io/astral-sh/uv,source=/uv,target=/bin/uv \
    --mount=type=cache,target=/root/.cache/uv \
    uv sync

CMD ["dev"]

##########
# Staging image
##########
FROM base AS staging

# install dependencies
ENV UV_NO_DEV=1
ENV UV_COMPILE_BYTECODE=1
RUN --mount=from=ghcr.io/astral-sh/uv,source=/uv,target=/bin/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-editable

CMD ["staging", \
    "WORKER_TIMEOUT=$(TIMEOUT)", \
    "COUNT_WORKERS=$(WORKERS)"]

##########
# Prod image
##########
FROM base AS prod

# install dependencies
ENV UV_NO_DEV=1
ENV UV_COMPILE_BYTECODE=1
RUN --mount=from=ghcr.io/astral-sh/uv,source=/uv,target=/bin/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-editable

CMD ["prod", \
    "COMPOSE_CERTS_PREFIX=/etc/nginx", \
    "KEYFILE_PATH=$(KEYFILE)", \
    "CERTFILE_PATH=$(CERTFILE)", \
    "WORKER_TIMEOUT=$(TIMEOUT)", \
    "COUNT_WORKERS=$(WORKERS)"]
