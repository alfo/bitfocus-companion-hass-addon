ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:461689c002a936097f751aa629e54bf9c81397676ac75d8e60f4aa822aba9314 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:8f764cb9f02e665b133d3abfcd968dccbe6e96fa1ff86ce5152799d671a45af4 AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
