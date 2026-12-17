ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:37daacec4abd7c12d74e272fa3972e7bddbf4b1757db75152c4417c18891fa68 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:947eda4a7ed82a8102c38767bb77e13165ae208a3702607ab80b6dc0172b5460 AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
