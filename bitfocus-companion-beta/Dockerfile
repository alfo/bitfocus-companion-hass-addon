ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:4365a047590ad1c1947083d8c889a219b54d8206478e4cc424b99d67e9bbfa22 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:2ee659e21cb6e298783b230a5b0015adfac4d81784ea4be5df0d7a993dc8b52b AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
