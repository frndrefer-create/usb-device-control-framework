"""
logger_setup.py
One place that writes every event twice:
  1. usb_activity.log   -> human-readable, timestamped text log
  2. events.json         -> structured JSON lines, one event per line,
                            used later by reporter.py to build the report
"""

import json
import logging
import os
from datetime import datetime

BASE_DIR = os.path.dirname(__file__)
LOG_FILE = os.path.join(BASE_DIR, "usb_activity.log")
EVENTS_FILE = os.path.join(BASE_DIR, "events.json")

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger("usb_framework")


def log_event(event_type, details):
    """
    event_type examples: 'DEVICE_CONNECTED', 'DEVICE_REMOVED',
                          'DEVICE_BLOCKED', 'FILE_CREATED',
                          'FILE_MODIFIED', 'FILE_DELETED'
    details: dict of extra structured fields for this event
    """
    timestamp = datetime.now().isoformat(timespec="seconds")

    # Human-readable line
    message = f"{event_type} | {details}"
    if event_type in ("DEVICE_BLOCKED", "SPOOF_SUSPECTED"):
        logger.warning(message)
    else:
        logger.info(message)
