ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:976b6c32a2632d1048a2b411cb2fc0cfd6fdf9cfed03c0eccf5159c780ebb792 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:380113f3ed8e2473d62c46bfaeeeb6cadee307d39980a02ebb03f5ebb6df0e5c AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
