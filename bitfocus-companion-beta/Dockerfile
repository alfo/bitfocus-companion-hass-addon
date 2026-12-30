ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:9cd102e14ef6dd1093642c21e247cf54b8a91f299da737c3b04ca83035298433 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:c8a0b78ec34ea8fba9b348df93255d000b35b964226cbb7e4396b576e34a4d3c AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
