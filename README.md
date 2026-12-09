**Host Bitfocus Companion on your Pi/Odroid/HassOS as a Home Assistant Add-on**

This setup allows you to run Companion directly within Home Assistant. It integrates smoothly with the Stream Deck Companion plugin and is likely compatible with Companion Satellite as well.

**Installation Instructions:**

    Open Home Assistant.

    Go to Add-ons.

    Click the button to add a new repository.

    Click the three dots in the upper right corner and select Repositories.

    Add this link:
    https://github.com/alfo/bitfocus-companion-hass-addon

    Click Save.

    Install the Companion add-on and start hosting Bitfocus Companion!

**To get started:**

    Create a Companion button on a Stream Deck page.

    Click "Open Companion Plugin General Configuration".

    Enter the IP address of your Home Assistant instance to connect.
    
    
**Troubleshooting**

Apparently, the add-on may cause problems with other add-ons that use USB devices plugged into the device running HassOS.
To work around this issue:

    Stop the other add-on(s) that use a USB device
    
    Restart the Companion add-on
    
    Then restart the other add-on(s)

## Release channels

- **Bitfocus Companion** — tracks the latest official stable release (recommended).
- **Bitfocus Companion (Beta)** — tracks published builds from Companion's `main` branch. The beta appears after the first successful automated build. It has a separate slug and persistent data, and does not start automatically on boot by default.

Both channels use the same service ports. Stop one before starting the other. To move your settings between channels, use a Companion configuration export/import and keep a backup before testing beta; do not assume that configurations from beta will be compatible with older stable versions.

## Automated updates

The [Update Companion add-ons](https://github.com/alfo/bitfocus-companion-hass-addon/actions/workflows/update-companion.yml) workflow runs hourly on GitHub-hosted runners (and can be run manually). It checks the stable release and the latest published beta image independently, pins both AMD64 and ARM64 image digests, and builds and checks the web interface on both platforms before updating an add-on's Dockerfile, version and changelog. If an image is missing or a build fails, the workflow leaves that channel's existing version untouched. The next hourly run retries.

No external runner, personal access token, or custom registry is needed. Enable GitHub Actions on this fork if prompted; the workflow uses the built-in GitHub token with repository content write access for its commit step. An occasional empty commit after 30 days without commits keeps the schedule active during quiet periods.

Home Assistant detects the new add-on version on refreshing the repository. Whether it installs an update automatically depends on your Home Assistant add-on auto-update preference.

Originally based on the Home Assistant add-on maintained by [avdmr](https://github.com/avdmr/bitfocus-companion-hass-addon). Companion itself is maintained by [Bitfocus](https://github.com/bitfocus/companion).
