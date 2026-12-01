from collections import deque

class TelemetryStore:
    def __init__(self, keys, seconds=60):
        self._keys = list(keys)
        self._seconds = seconds
        self.clear()

    def clear(self):
        self.values = {key: 0.0 for key in self._keys}
        self._times = deque()
        self._history = {key: deque() for key in self._keys}

    def add(self, values, time):
        self._times.append(time)
        for key in self._keys:
            self.values[key] = values[key]
            self._history[key].append(values[key])
        while self._times[0] < time - self._seconds:
            self._times.popleft()
            for history in self._history.values():
                history.popleft()

    def series(self, key):
        return list(self._times), list(self._history[key])