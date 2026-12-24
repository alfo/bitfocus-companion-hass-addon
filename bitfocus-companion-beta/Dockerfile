ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:9d427a656bc7508523d213852fffc172c526a4ff0253d16ceb1f0c33f76e714f AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:f4aa83cd7cc6d3651874662a9f3f4f4fd1806bde9e845f8900ad782c8fd3e832 AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
