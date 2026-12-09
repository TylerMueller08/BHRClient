import math, random, time
from backend.channel_groups import INPUTS, OUTPUTS
from backend.states import ARMED, FIRE, LOADED, LOADING, PURGE, PURGED, UNARMED

LOAD_SECONDS = 3
_KEY_OF_CODE = {output.code: output.key for output in OUTPUTS}

class FakeRocket:
    def __init__(self, clock=time.monotonic):
        self._clock = clock
        self._start = clock()
        self._text = ""
        self._loading_since = 0.0
        self.state = UNARMED

    def handle(self, data):
        """Feed bytes the dasbhoard sent. Returns lines to answer."""
        self._text += data.decode("ascii", errors="replace")
        *lines, self._text = self._text.split("\n")
        replies = []
        for line in lines:
            parts = line.strip().split(",")
            if len(parts) == 3 and parts[0] == "CMD" and parts[1].isdigit() and parts[2].isdigit():
                replies.append(f"ACK,{parts[2]}")
                self._apply(_KEY_OF_CODE.get(int(parts[1])))
        return replies

    def _apply(self, key):
        if key == "arm":
            self.state = ARMED
        elif self.state == UNARMED:
            return
        elif key == "disarm":
            self.state = UNARMED
        elif key == "load" and self.state == ARMED:
            self.state = LOADING
            self._loading_since = self._clock()
        elif key == "loaded" and self.state == LOADING:
            self.state = LOADED
        elif key == "fire":
            self.state = FIRE
        elif key == "purge":
            self.state = PURGE
        elif key == "purged":
            self.state = PURGED

    def telemetry(self):
        time = self._clock() - self._start
        if self.state == LOADING and self._clock() - self._loading_since >= LOAD_SECONDS:
            self.state = LOADED
        spread = 3 if self.state == FIRE else 0.3
        values = {
            "pt": 95 + 3 * math.sin(time) + random.uniform(-0.5, 0.5),
            "tank": 12 + random.uniform(-0.05, 0.05),
            "engine": 60 + random.uniform(-3, 3) if self.state == FIRE else random.uniform(0, 0.3),
            "cont1": 1,
            "cont2": 1,
            "state": self.state,

            "altitude": 30 + random.uniform(-1, 1) if self.state == FIRE else 0,
            "roll": random.uniform(-spread, spread),
            "pitch": random.uniform(-spread, spread),
            "yaw": (time * 20) % 360 if self.state == FIRE else random.uniform(-spread, spread),
        }
        fields = [f"{values.get(channel.key, 0):.2f}" for channel in INPUTS]
        return ",".join(fields) + f",{int(time * 1000)}"