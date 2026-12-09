import math, random, time
from pathlib import Path

from PySide6.QtCore import QObject, QTimer, Property, Signal, Slot
from PySide6.QtGui import QVector3D

from backend import config
from backend.channel import Output
from backend.channel_groups import BY_KEY, GAUGES, INPUTS, OUTPUTS, STATUSES
from backend.command_queue import CommandQueue
from backend.connection import Connection
from backend.log_file import LogFile
from backend.protocol import parse_line
from backend.telemetry_store import TelemetryStore

BASE = Path(__file__).resolve().parent.parent
CONFIG_FILE = BASE / "config.json"
LOG_FOLDER = BASE / "logs"

class TelemetryController(QObject):
    dataChanged = Signal()
    linkChanged = Signal()
    attitudeChanged = Signal()
    logLine = Signal(str)
    stateReceived = Signal(int)

    def __init__(self):
        super().__init__()
        saved = config.load(CONFIG_FILE)
        self._store = TelemetryStore([channel.key for channel in INPUTS])
        self._logfile = LogFile(LOG_FOLDER)
        self._connection = Connection(saved["port"], saved["baud"])
        self._queue = CommandQueue(self._connection.send, self._record, self._set_command_status)
        self._command_status = "Ready"
        self._start = time.monotonic()
        self._attitude = QVector3D(0, 0, 0)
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
        kind, data = parse_line(line)
        if kind is None:
            return
        self._record("RECEIVED", line.strip(), show=(kind != "telemetry"))
        if kind == "telemetry":
            self._store.add(data, time.monotonic() - self._start)
            self._graph_dirty = True
            self.dataChanged.emit()
            self.stateReceived.emit(int(round(data["state"])))
        elif kind == "ack":
            self._queue.handle_ack(data)


    # ----- Connection Events -----
    def _on_opened(self, message):
        self._start = time.monotonic()
        self._store.clear()
        self.dataChanged.emit()
        self._refresh_graph()
        try:
            self._logfile.open()
        except OSError as e:
            self._record("ERROR", f"Could not create log file: {e}")

        config.save(CONFIG_FILE, self._connection.port, self._connection.baud)
        self._record("SYSTEM", message)

    def _on_closed(self, message):
        self._record("SYSTEM", message)
        self._queue.cancel()
        self._logfile.close()

    def _on_error(self, message):
        self._record("ERROR", message)

    def _on_connection_changed(self):
        self.linkChanged.emit()

    def send_output(self, key):
        output = BY_KEY.get(key)
        if not isinstance(output, Output):
            return False
        if not self._connection.connected:
            self._record("ERROR", "Not connected")
            self._set_command_status("Not connected")
            return False
        self._queue.send(output)
        return True


    # ----- Helpers -----
    def _record(self, kind, text, show=True):
        line = self._logfile.write(kind, text)
        if show:
            self.logLine.emit(line)

    def _set_command_status(self, text):
        self._command_status = text
        self.linkChanged.emit()

    def _refresh_graph(self):
        if self._graph is None:
            return
        channel = BY_KEY[self._active]
        times, values = self._store.series(channel.key)
        self._graph.update_plot(times, values, channel.label, channel.color, channel.unit)

    def _tick(self):
        self._queue.tick()
        elapsed = time.monotonic() - self._start
        self._attitude = QVector3D(
            4 * math.sin(elapsed * 2.0 + random.random() + 5),
            (90 * elapsed) % 360,
            4 * math.sin(elapsed * 2.6),
        )
        self.attitudeChanged.emit()
        if self._graph_dirty:
            self._graph_dirty = False
            self._refresh_graph()

    def cleanup(self):
        self._timer.stop()
        self._connection.close()
        self._logfile.close()


    # ----- Called from QML -----
    @Slot(QObject)
    def registerGraph(self, item):
        self._graph = item
        self._refresh_graph()

    @Slot(str)
    def selectGauge(self, key):
        if any(channel.key == key for channel in GAUGES):
            self._active = key
            self.dataChanged.emit()
            self._refresh_graph()

    @Slot(str)
    def sendCommand(self, key):
        output = BY_KEY.get(key)
        if output not in OUTPUTS:
            return
        if not self._connection.connected:
            self._record("ERROR", "Not connected")
            self._set_command_status("Not connected")
            return
        self._queue.send(output)

    @Slot(str)
    def sendRaw(self, text):
        text = text.strip()
        if text and self._connection.send((text + "\n").encode()):
            self._record("SENT", text)
        elif text:
            self._record("ERROR", "Not connected")

    @Slot()
    def toggleConnection(self):
        self._connection.toggle()

    @Slot()
    def refreshPorts(self):
        self._connection.refresh_ports()


    # ----- QML Reads -----
    @Property("QVariantList", constant=True)
    def gauges(self): return [channel.to_qml() for channel in GAUGES]

    @Property("QVariantList", constant=True)
    def statuses(self): return [channel.to_qml() for channel in STATUSES]

    @Property("QVariantList", constant=True)
    def outputs(self): return [channel.to_qml() for channel in OUTPUTS]

    @Property("QVariantMap", notify=dataChanged)
    def values(self): return self._store.values

    @Property(QVector3D, notify=attitudeChanged)
    def attitude(self): return self._attitude

    @Property(str, notify=dataChanged)
    def activeGauge(self): return self._active

    @Property(bool, notify=linkChanged)
    def connected(self): return self._connection.connected

    @Property(bool, notify=linkChanged)
    def live(self): return self._connection.live

    @Property(str, notify=linkChanged)
    def status(self): return self._connection.status

    @Property(int, notify=linkChanged)
    def rate(self): return self._connection.rate

    @Property(bool, notify=linkChanged)
    def commandStatus(self): return self._command_status

    @Property("QVariantList", notify=linkChanged)
    def ports(self): return self._connection.ports

    @Property(str, notify=linkChanged)
    def port(self): return self._connection.port

    @port.setter
    def port(self, value):
        self._connection.port = value

    @Property(int, notify=linkChanged)
    def baud(self): return self._connection.baud

    @baud.setter
    def baud(self, value):
        self._connection.baud = int(value)