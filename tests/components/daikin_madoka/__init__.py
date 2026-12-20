from tests.testing_helpers import ComponentManifestOverride


def override_manifest(manifest: ComponentManifestOverride) -> None:
    # Exercise ClimateCall and the reply decoder with real entities, without a BLE stack.
    manifest.dependencies = [
        *manifest.dependencies,
        "binary_sensor",
        "climate",
        "sensor",
        "text_sensor",
    ]
