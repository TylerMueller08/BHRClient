import time
from pathlib import Path

from PySide6.QtCore import QObject, QTimer, Property, Signal, Slot

from backend import settings
from backend.channel_groups import BY_KEY, GAUGES, INPUTS, OUTPUTS, STATUSES
from backend.command_queue import CommandQueue
from backend.connection import Connection
# from backend.log_file import LogFile
from backend.protocol import parse_line
from backend.telemetry_store import TelemetryStore

BASE = Path(__file__).resolve().parent.parent
SETTINGS_FILE = BASE / "settings.json"
LOG_FOLDER = BASE / "logs"

class TelemetryController(QObject):
    pass