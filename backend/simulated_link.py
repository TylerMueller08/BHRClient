from PySide6.QtCore import QObject, QTimer, Signal
from backend.fake_rocket import FakeRocket

class SimulatedLink(QObject):
    lineReceived = Signal(str)
    stateChanged = Signal(bool, str)
    error = Signal(str)

    def __init__(self, interval_ms=50):
        super().__init__()
        self._rocket = FakeRocket()
        self._replies = []
        self._timer = QTimer(self)
        self._timer.setInterval(interval_ms)
        self._timer.timeout.connect(self._tick)

    def open(self):
        self._rocket = FakeRocket()
        self._timer.start()
        self.stateChanged.emit(True, "Connected to TEST MODE (simulated rocket)")
        self.lineReceived.emit("STARTUP_OK")

    def close(self):
        if self._timer.isActive():
            self._timer.stop()
            self.stateChanged.emit(False, "Disconnected")

    def send(self, data):
        if not self._timer.isActive():
            return False
        self._replies += self._rocket.handle(data)
        return True

    def _tick(self):
        while self._replies:
            self.lineReceived.emit(self._replies.pop(0))
        self.lineReceived.emit(self._rocket.telemetry())