# The agent needs glibc: Debian, not Alpine
FROM debian:bookworm-slim

# Pinned by scripts/update.py
ARG AGENT_VERSION=0.13.10
ARG AGENT_SHA256_AMD64=584cccb3702beec086eefb42f845d32f2affeb632cf86d77e5588195a3d9f549
ARG AGENT_SHA256_ARM64=96d8abf28c2d1a6cde204b2d08eb339aca6250aee970b74137e5884e6033d559

RUN apt-get update \
 && apt-get install -y --no-install-recommends ca-certificates curl nginx openssl procps python3 tzdata \
 && rm -rf /var/lib/apt/lists/* \
 && useradd --create-home --shell /bin/bash phonebox

ARG TARGETARCH
# The "packaged" file tells the agent that Home Assistant updates it, so it never replaces its own files
RUN set -eu; \
    case "${TARGETARCH}" in \
      amd64) rid=linux-x64; sum="${AGENT_SHA256_AMD64}" ;; \
      arm64) rid=linux-arm64; sum="${AGENT_SHA256_ARM64}" ;; \
      *) echo "Unsupported architecture: ${TARGETARCH}" >&2; exit 1 ;; \
    esac; \
    curl -fsSL --retry 3 -o /tmp/agent.tar.gz \
      "https://github.com/ersinkoc/phonebox/releases/download/v${AGENT_VERSION}/PhoneBoxAgent-${AGENT_VERSION}-${rid}.tar.gz"; \
    echo "${sum}  /tmp/agent.tar.gz" | sha256sum -c -; \
    mkdir -p /opt/phonebox; \
    tar -xzf /tmp/agent.tar.gz -C /opt/phonebox --no-same-owner; \
    rm -f /tmp/agent.tar.gz /opt/phonebox/*.pdb; \
    echo home-assistant > /opt/phonebox/packaged; \
    chmod -R a+rX,go-w /opt/phonebox

COPY PHONEBOX-LICENSE /opt/phonebox/LICENSE
COPY nginx.conf ingress.js run.py /app/

ARG APP_VERSION=dev
ARG APP_ARCH=amd64
LABEL \
  io.hass.type="app" \
  io.hass.version="${APP_VERSION}" \
  io.hass.arch="${APP_ARCH}" \
  org.opencontainers.image.title="PhoneBox Agent for Home Assistant (unofficial)" \
  org.opencontainers.image.source="https://github.com/marcolinux46/ha-app-phonebox" \
  org.opencontainers.image.licenses="MIT"

CMD ["python3", "-u", "/app/run.py"]
