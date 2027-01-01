ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:3f60ab5e88bc1d96d12567ea5a8bad0266cd12d3629bbb7169e2ac18346f786a AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:b0cc6afc20b99290d79adbbf75055dc95788824d23f15a1f501c7ad7502b136f AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
