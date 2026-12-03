"""
reporter.py
Run this any time to turn events.json into a readable summary report:
    python3 reporter.py
Produces report.txt in this same folder.
"""

import json
import os
from collections import Counter
from datetime import datetime

BASE_DIR = os.path.dirname(__file__)
EVENTS_FILE = os.path.join(BASE_DIR, "events.json")
REPORT_FILE = os.path.join(BASE_DIR, "report.txt")


def load_events():
    events = []
    if not os.path.exists(EVENTS_FILE):
        return events
    with open(EVENTS_FILE) as f:
        for line in f:
            line = line.strip()
            if line:
                events.append(json.loads(line))
    return events


def build_report(events):
    lines = []
    lines.append("USB DEVICE CONTROL & MONITORING FRAMEWORK — AUDIT REPORT")
    lines.append(f"Generated: {datetime.now().isoformat(timespec='seconds')}")
    lines.append(f"Total events recorded: {len(events)}")
    lines.append("=" * 70)

    counts = Counter(e["event_type"] for e in events)
    lines.append("\nEVENT SUMMARY")
    lines.append("-" * 70)
    for event_type, count in counts.most_common():