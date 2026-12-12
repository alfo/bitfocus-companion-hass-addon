ARG BUILD_ARCH=aarch64

# Selecteer de juiste image op basis van de architectuur linux/arm64=aarch64_image linux/amd64=amd64_image

FROM ghcr.io/bitfocus/companion/companion:main@sha256:13e8d9e5269ee89eee04d6d434d1c23b039335768b22a07f88b95377eee9fccf AS aarch64_image
FROM ghcr.io/bitfocus/companion/companion:main@sha256:d9b21b2622c0d77a84be23083161eab258f192415085f23b9a532464833e038f AS amd64_image

# De eigenlijke image die wordt gebruikt
FROM ${BUILD_ARCH}_image

USER root

# Kopieer het startup script
COPY run.sh /run_companion.sh
RUN chmod +x /run_companion.sh

# Verander het entrypoint
ENTRYPOINT ["/run_companion.sh"]
