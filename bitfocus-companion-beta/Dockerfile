ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:4e13cbf7249016ded6ddb6a31758e948904a2f68b1b7a55e3a764bee22bb5667 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:82d1d5d03e5c45784628f54809c4b1353b9de9dbd1a3fad6162302f674d8ead8 AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
