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
        pass

    def close(self):
        pass

    def send(self, data):
        pass

    def _tick(self):
        pass