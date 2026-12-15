"""PlatformIO target that uploads the built firmware through Syndetis's own
update page, the same request the browser makes from /update.

    pio run -t ota

The device must already be showing Settings -> Firmware Update, and this
computer must be on its hotspot (or on the same Ethernet subnet). The host
defaults to the hotspot address; set custom_ota_host in platformio.ini or the
SYNDETIS_OTA_HOST environment variable for an Ethernet address.
"""
import os

Import("env")  # noqa: F821 - provided by PlatformIO

host = os.environ.get("SYNDETIS_OTA_HOST") or env.GetProjectOption("custom_ota_host", "192.168.4.1")
base = "http://%s:8080" % host
firmware = "$BUILD_DIR/${PROGNAME}.bin"

# The firmware rejects the upload unless Origin matches its own address and the
# body is a raw application image, so both headers are required.
env.AddCustomTarget(
    name="ota",
    dependencies=firmware,
    actions=[
        'curl --fail-with-body --connect-timeout 10 --max-time 620 '
        '-H "Origin: %s" -H "Content-Type: application/octet-stream" '
        '--data-binary "@%s" %s/update/upload' % (base, firmware, base)
    ],
    title="OTA upload",
    description="Upload firmware through the device's Firmware Update page",
)
