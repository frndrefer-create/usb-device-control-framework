"""
approve_device.py
Run this after monitor.py has logged a device as UNKNOWN/blocked, to
add it to the allowlist so next time it's trusted and file auditing
kicks in. This is how you build up your own list of approved USB
drives for testing.

Usage:
    python3 approve_device.py
    (then pick the device from the list of recently seen devices)
"""

import json
import os

from policy import add_to_allowlist, load_policy

EVENTS_FILE = os.path.join(os.path.dirname(__file__), "events.json")


def recent_unknown_devices():
    seen = {}
    if not os.path.exists(EVENTS_FILE):
        return []
    with open(EVENTS_FILE) as f:
        for line in f:
            if not line.strip():
                continue
            e = json.loads(line)
            if e["event_type"] in ("DEVICE_UNKNOWN_BLOCKED_BY_DEFAULT", "DEVICE_BLOCKED"):
                seen[e.get("fingerprint", "?")] = e
    return list(seen.values())


def main():
    candidates = recent_unknown_devices()
    if not candidates:
        print("No unknown/blocked devices found in events.json yet.")
        print("Plug in a USB drive with monitor.py running first.")
        return
