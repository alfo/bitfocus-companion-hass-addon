ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:a5f29e6c8d4e9b82ed548ccc15d29c9616e8f1a1eb29a299329fe407b6578a95 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:130e1660d9490a898e3a7b7139d7d5f86e1cceb1c623d3fcebfe915a7baec3f6 AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
