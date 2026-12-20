ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:2cf52d1fc4c598c5373ce6eb2cd9db7bcc4f52c310a1ef83135ab15cca565b71 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:e12479e4732f536bf5a21379d5378eb8769bf629c8bc552b15a6f3d3f3d3560f AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
