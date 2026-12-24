ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:629f2d5b318ce307bdfdb3f113b21c4361d699146ec586352d9086e27e231084 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:9426f58544f78d99b8fa88e0e3b6d3903ba277921c6aae29b07927edd480d081 AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
