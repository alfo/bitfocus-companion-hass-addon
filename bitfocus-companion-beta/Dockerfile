ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:8bbe68a29e2fe2381474354157eb1f4359be2187290677e11588104a9aed04a9 AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:ceea3e3eb027442b709328aa8d0eadd1fc989c191b43fa80cdb6e696e14fb939 AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
