ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:8a7bce29882d30d49d07295e91a581fb6237e568baaa4aac4264b11595038b2d AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:b0e2239444295e81de730d7b2bab47704a632c4b4a8900e993426aed911e3abc AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
