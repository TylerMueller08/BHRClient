from PySide6.QtCore import QObject, QTimer, Property, Signal, Slot
from backend.sequence import Sequence

class SequenceController(QObject):
    changed = Signal()

    def __init__(self, telemetry):
        super().__init__()
        self._telemetry = telemetry
        self._sequence = Sequence(telemetry.send_output)
        self._shown = None

        telemetry.stateReceived.connect(self._on_rocket_state)
        telemetry.linkChanged.connect(self._on_link_changed)

        self._timer = QTimer(self)
        self._timer.setInterval(100)
        self._timer.timeout.connect(self._tick)
        self._timer.start()

    def _on_rocket_state(self, state):
        self._sequence.on_telemetry(state)
        self._publish()

    def _on_link_changed(self):
        if not self._telemetry.connected:
            self._sequence.forget_rocket()

    def _tick(self):
        self._sequence.tick()
        self._publish()

    def _publish(self):
        s = self._sequence
        now = (s.name, s.color, s.note, s.button, s.button_color, s.button_enabled, s.button_hold, s.can_abort)
        if now != self._shown:
            self._shown = now
            self.changed.emit()

    @Slot()
    def pressMain(self):
        self._sequence.press()
        self._publish()

    @Slot()
    def pressAbort(self):
        self._sequence.abort()
        self._publish()

    @Property(str, notify=changed)
    def name(self): return self._sequence.name

    @Property(str, notify=changed)
    def color(self): return self._sequence.color

    @Property(str, notify=changed)
    def note(self): return self._sequence.note

    @Property(str, notify=changed)
    def button(self): return self._sequence.button

    @Property(str, notify=changed)
    def buttonColor(self): return self._sequence.button_color

    @Property(bool, notify=changed)
    def buttonEnabled(self): return self._sequence.button_enabled

    @Property(bool, notify=changed)
    def buttonHold(self): return self._sequence.button_hold

    @Property(bool, notify=changed)
    def canAbort(self): return self._sequence.can_abort