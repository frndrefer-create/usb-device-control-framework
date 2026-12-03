"""
policy.py
Loads allowlist.json and decides whether a fingerprinted device is
ALLOWED, BLOCKED, or UNKNOWN (not explicitly listed either way).

allowlist.json format:
{
    "allow": ["0781:5591:AA00000000012345"],
    "block": ["1234:5678:FAKE000001"]
}

Policy used by this framework:
  - If a fingerprint is in "block"           -> BLOCKED
  - If a fingerprint is in "allow"           -> ALLOWED
  - If it's in neither list                  -> UNKNOWN (treated as
    blocked-by-default, since an unrecognized device is exactly what
    this tool exists to catch)
"""

import json
import os

ALLOWLIST_PATH = os.path.join(os.path.dirname(__file__), "allowlist.json")


def load_policy(path=ALLOWLIST_PATH):
    if not os.path.exists(path):
        return {"allow": [], "block": []}
    with open(path, "r") as f:
        data = json.load(f)
    data.setdefault("allow", [])
    data.setdefault("block", [])
    return data


def check_policy(fingerprint_str, policy=None):
    """
    Returns one of: 'ALLOWED', 'BLOCKED', 'UNKNOWN'
    """
    if policy is None: