ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:af9c26b3902f816fe3b4c3091a168d745dfabc70e979ee10dba0b9e21cb76a62 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:63ad6c04d464095dafeee14fe72e06d88c3d74ab4e653f0500e8f4f5cd98cffc AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
