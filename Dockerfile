##########
# Base
##########
FROM fedora:42 AS base

RUN dnf update -y && \
    dnf install -y python3 make && \
    dnf clean all && \
    rm -rf /var/cache/dnf

WORKDIR "/"

COPY app app
COPY static static
COPY pyproject.toml .
COPY Makefile Makefile

# install dependencies
ENV UV_LINK_MODE=copy
RUN --mount=from=ghcr.io/astral-sh/uv,source=/uv,target=/bin/uv \
    --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,target=/wheels,source=./wheels \
    uv pip install --system .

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

ENTRYPOINT ["make"]

##########
# Dev image
##########
FROM base AS dev

CMD ["dev"]

##########
# Staging image
##########
FROM base AS staging

CMD ["staging", \
    "WORKER_TIMEOUT=$(TIMEOUT)", \
    "COUNT_WORKERS=$(WORKERS)"]

##########
# Prod image
##########
FROM base AS prod

CMD ["prod", \
    "COMPOSE_CERTS_PREFIX=/etc/nginx", \
    "KEYFILE_PATH=$(KEYFILE)", \
    "CERTFILE_PATH=$(CERTFILE)", \
    "WORKER_TIMEOUT=$(TIMEOUT)", \
    "COUNT_WORKERS=$(WORKERS)"]
