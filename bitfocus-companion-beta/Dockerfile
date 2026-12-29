ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:8a2e9ef7e775ae1e4a99c955fed3a5725cbada068f2efd48dd702fb578a5b8dc AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:fe525eaffc8b1d42916521905f21f73963cdf48b91e7811b9929e18fa7584843 AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
