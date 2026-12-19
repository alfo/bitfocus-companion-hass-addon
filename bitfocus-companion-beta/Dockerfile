ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:60655c357d7bc75cddfcd0e70ee19e56d89bb28dd23bcde6cc2eecde8e356ba5 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:0bba505b6c945d848e75fb1741e44361ebed3e373c42c92116bab26973bbf3fc AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
