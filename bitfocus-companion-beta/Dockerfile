ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:4765e350c452b210e28a919dcd4ffaaa3f495080e80a8b794d47e40bd338fe71 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:c1905f86d76165cc2fce74125e58a5fecf6d2a4b254a14255de2bd0c6b6090a8 AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
