import time

from PySide6.QtCore import QObject, QTimer, Signal
from backend.ports import TEST_PORT, list_ports
from backend.serial_link import SerialLink
from backend.simulated_link import SimulatedLink

NO_DATA_AFTER = 1.0   # Seconds before link counts as "not live".

class Connection(QObject):
    lineReceived = Signal(str) # Line from rocket
    opened = Signal(str) # Connected
    closed = Signal(str) # Disconnected
    error = Signal(str)
    changed = Signal() # Anything the screen shows

    def __init__(self, port, baud):
        super().__init__()
        self.ports = list_ports()
        self.port = port if port in self.ports else self.ports[0]
        self.baud = int(baud)
        self.connected = False
        self.status = "Disconnected"
        self.live = False
        self.rate = 0
        self._link = None
        self._last_line = 0.0
        self._lines = 0
        self._rate_since = time.monotonic()

        self._timer = QTimer(self)
        self._timer.setInterval(250)
        self._timer.timeout.connect(self._watch)
        self._timer.start()

    def refresh_ports(self):
        self.ports = list_ports()
        if self.port not in self.ports[0]:
            self.port = self.ports[0]
        self.changed.emit()

    def toggle(self):
        if self.connected:
            self.close()
        else:
            self.open()

    def open(self):
        pass

    def close(self):
        pass

    def send(self, data):
        pass

    def _on_line(self, line):
        pass

    def _on_state(self, connected, message):
        pass

    def _watch(self):
        now = time.monotonic()
        live = self.connected and now - self._last_line < NO_DATA_AFTER
        changed = live != self.live
        self.live = live
        if now - self._rate_since >= 1.0:
            self.rate = self._lines if self.connected else 0
            self._lines, self._rate_since = 0, now
            changed = True
        if changed:
            self.changed.emit()