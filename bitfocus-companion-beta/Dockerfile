ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:14db1d6c05e23493d7384d7b3a653b88cd4958f7064e33acf43fdde26c11dc6b AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:0f2119eb1646f4168e8e73fadf37d0cdb5f5c63c230e09f1b84984b3b65a908a AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
