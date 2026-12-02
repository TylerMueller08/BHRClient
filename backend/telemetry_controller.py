import time
from pathlib import Path

from PySide6.QtCore import QObject, QTimer, Property, Signal, Slot

from backend import settings
from backend.channel_groups import BY_KEY, GAUGES, INPUTS, OUTPUTS, STATUSES
from backend.command_queue import CommandQueue
from backend.connection import Connection
from backend.log_file import LogFile
from backend.protocol import parse_line
from backend.telemetry_store import TelemetryStore

BASE = Path(__file__).resolve().parent.parent
SETTINGS_FILE = BASE / "settings.json"
LOG_FOLDER = BASE / "logs"

class TelemetryController(QObject):
    dataChanged = Signal()
    linkChanged = Signal()
    logLine = Signal(str)

    def __init__(self):
        super().__init__()
        saved = settings.load(SETTINGS_FILE)
        self._store = TelemetryStore([channel.key for channel in INPUTS])
        self._logfile = LogFile(LOG_FOLDER)
        self._connection = Connection(saved["port"], saved["baud"])
        self._queue = CommandQueue(self._connection.send, self._record, self._set_command_status)
        self._command_status = "Ready"
        self._start = time.monotonic()
        self._active = GAUGES[0].key
        self._graph = None
        self._graph_dirty = False

        self._connection.lineReceived.connect(self._on_line)
        self._connection.opened.connect(self._on_opened)
        self._connection.closed.connect(self._on_closed)
        self._connection.error.connect(self._on_error)
        self._connection.changed.connect(self._on_connection_changed)

        self._timer = QTimer(self)
        self._timer.setInterval(33)
        self._timer.timeout.connect(self._tick)
        self._timer.start()

    # ----- From the Rocket -----
    def _on_line(self, line):
        pass


    # ----- Connection Events -----
    def _on_opened(self, message):
        pass

    def _on_closed(self, message):
        pass

    def _on_error(self, message):
        pass

    def _on_connection_changed(self):
        pass


    # ----- Helpers -----
    def _record(self, kind, text, show=True):
        pass

    def _set_command_status(self, text):
        pass

    def _refresh_graph(self):
        pass

    def _tick(self):
        pass

    def cleanup(self):
        pass


    # ----- Called from QML -----
    @Slot(QObject)
    def registerGraph(self, item):
        pass

    @Slot(str)
    def selectGauge(self, key):
        pass

    @Slot(str)
    def sendCommand(self, key):
        pass

    @Slot(str)
    def sendRaw(self, text):
        pass

    @Slot()
    def toggleConnection(self):
        pass

    @Slot()
    def refreshPorts(self):
        pass


    # ----- QML Reads -----