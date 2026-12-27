ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:58e205451f743e94798e517c923aef120c548321c9e52d430dc26e339d257747 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:f989765805ca84d457d663a5bf68e1860547c5998fe0929bd20fa6fc3a42f4ca AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
