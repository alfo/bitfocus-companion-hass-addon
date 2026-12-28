ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:de38fc413c7484e4ddd0963ee3d91384c9af891d6a4e1d97cbce787c7ea1b374 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:0cfe7e06d5eeda6d4d6228fd933cc0d9d5cd5a480818237d74a9353caf868651 AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
