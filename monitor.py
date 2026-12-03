"""
monitor.py
THE ENTRY POINT. Run this file.

Workflow (matches the project's flowchart):
  1. Monitor USB ports for connect/disconnect (pyudev)
  2. Extract device info (device_info.py)
  3. Check allowlist/blocklist (policy.py)
  4. Allow or block + log (logger_setup.py)
  5. If allowed and mounted, start file-transfer auditing (auditor.py)
  6. On disconnect, stop auditing
  (Final report is generated separately by reporter.py, run any time)
"""

import time

import pyudev

from auditor import start_watching, stop_watching
from device_info import fingerprint, get_device_info, looks_spoofed
from logger_setup import log_event
from policy import check_policy, load_policy

# Tracks active file-system observers so we can stop them on removal
active_audits = {}  # device_node -> Observer


def find_mount_point(device_node, retries=10, delay=1):
    """
    After a USB device is added, the OS takes a moment to auto-mount it.
    Poll /proc/mounts for up to `retries` seconds looking for this
    device node's mount point.
    """
    for _ in range(retries):
        with open("/proc/mounts") as f:
            for line in f:
                parts = line.split()
                if len(parts) >= 2 and parts[0] == device_node:
                    return parts[1]
        time.sleep(delay)