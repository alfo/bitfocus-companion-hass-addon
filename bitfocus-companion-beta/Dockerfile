ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:16145a5965465a2fae048c0d24edc4472a441617063672fdd918bea26a68bce8 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:427c4b57c577b27aec3be37020f7de62b308e5e1e7212c213017bf21942144bb AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
