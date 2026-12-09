ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:1dfda031c3862e2c5e3071ac6937722f4a3bb34511cd683c8dd2e5ea8ab62df8 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:a3599650c81889d538c662a668b214c3e629584b4ec46a6732ada315f97a2f71 AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
