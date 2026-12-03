"""
device_info.py
Extracts identifying information (Vendor ID, Product ID, Serial, Label)
from a USB block device using pyudev.

This is "device fingerprinting" — the same ID triplet is used later to
check the device against the allowlist/blocklist, and to flag devices
that give suspicious or spoofed-looking IDs.
"""


def get_device_info(device):
    """
    Given a pyudev Device object, return a dict of its identifying fields.
    Falls back to 'UNKNOWN' for any field the device doesn't report
    (some cheap/spoofed devices omit fields on purpose).
    """
    info = {
        "device_node": device.device_node,
        "vendor_id": device.get("ID_VENDOR_ID", "UNKNOWN"),
        "product_id": device.get("ID_MODEL_ID", "UNKNOWN"),
        "serial": device.get("ID_SERIAL_SHORT", device.get("ID_SERIAL", "UNKNOWN")),
        "vendor_name": device.get("ID_VENDOR", "UNKNOWN"),
        "model_name": device.get("ID_MODEL", "UNKNOWN"),
        "fs_label": device.get("ID_FS_LABEL", ""),
        "fs_type": device.get("ID_FS_TYPE", ""),
    }
    return info


def fingerprint(info):
    """
    Build a single identifying string used as the lookup key against
    the allowlist/blocklist: VENDORID:PRODUCTID:SERIAL
    """
    return f'{info["vendor_id"]}:{info["product_id"]}:{info["serial"]}'


def looks_spoofed(info):
    """