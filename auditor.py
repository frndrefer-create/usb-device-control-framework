"""
auditor.py
Watches a mounted USB drive's filesystem for file creation,
modification and deletion, and logs each one. This is the
"track which files were transferred, by whom and when" requirement.

Uses the 'watchdog' library, which listens to OS filesystem events
directly rather than repeatedly re-scanning the directory.
"""

import hashlib
import os

from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

from logger_setup import log_event

# Anything bigger than this is flagged as a large transfer worth a second look
LARGE_FILE_THRESHOLD_MB = 100


def hash_file(path, algo="sha256"):
    """Return a short hash of a file's contents for integrity auditing."""
    try:
        h = hashlib.new(algo)
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                h.update(chunk)
        return h.hexdigest()[:16]  # short form is enough for a log entry
    except (OSError, PermissionError):
        return "UNREADABLE"


class USBFileHandler(FileSystemEventHandler):
    def __init__(self, device_node):
        self.device_node = device_node

    def _size_mb(self, path):
        try: