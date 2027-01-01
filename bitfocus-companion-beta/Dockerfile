ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:aeff7da4c10493f275e4ed74cda97dc45e2886bf6fcda803e4a2c72300838989 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:766c48b7b287a1f6e9cf9394cc1160ee1dbc2b77c3bb48d571c080df63c30cfd AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
