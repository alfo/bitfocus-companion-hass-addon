ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:505d31c24204a89f13c1aabcb76ad1120cef2b80ecc815734a1a1cf2fd1c058b AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:9cf0092ef58205e88ce5a0189cdf0c3d989a92b85247c8cc1337bfd6f9974df0 AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
