ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:0d8eacd8731bcfb0d62c7293fa295c7041a610fc689fa3bd9926652813b7e928 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:833a3768f72fd4c1714b24adcdad8bae5f4b442a58ff55d0db66d3fdebcfa2cd AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
