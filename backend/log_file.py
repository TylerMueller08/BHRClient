import csv
from datetime import datetime
from pathlib import Path

class LogFile:
    def __init__(self, folder, channels):
        self._folder = Path(folder)
        self._keys = [channel.key for channel in channels]
        self._headers = [self._header(channel) for channel in channels]
        self._cmd_file = None
        self._cmd_writer = None
        self._tel_file = None
        self._tel_writer = None

    @staticmethod
    def _header(channel):
        label = getattr(channel, "label", None) or channel.key
        unit = getattr(channel, "unit", None)
        return f"{label} [{unit}]" if unit else label

    def open(self):
        self.close()
        self._folder.mkdir(exist_ok=True)
        stamp = f"{datetime.now():%Y-%m-%d_%H%M%S}"

        self._cmd_file = open(self._folder / f"{stamp}_commands.csv", "a", newline="", encoding="utf-8")
        self._cmd_writer = csv.writer(self._cmd_file)
        self._cmd_writer.writerow(["Timestamp", "Direction", "Data"])
        self._cmd_file.flush()

        self._tel_file = open(self._folder / f"{stamp}_telemetry.csv", "a", newline="", encoding="utf-8")
        self._tel_writer = csv.writer(self._tel_file)
        self._tel_writer.writerow(["Timestamp"] + self._headers)
        self._tel_file.flush()

    def write(self, kind, text):
        stamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        if self._cmd_file:
            try:
                self._cmd_writer.writerow([stamp, kind, text])
                self._cmd_file.flush()
            except OSError:
                self._cmd_file = None
                self._cmd_writer = None
        return f"[{stamp}] {kind}: {text}"

    def write_telemetry(self, values):
        stamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        if self._tel_file:
            try:
                self._tel_writer.writerow([stamp] + [values[key] for key in self._keys])
                self._tel_file.flush()
            except OSError:
                self._tel_file = None
                self._tel_writer = None

    def close(self):
        for file in (self._cmd_file, self._tel_file):
            if file:
                try:
                    file.close()
                except OSError:
                    pass
        self._cmd_file = self._cmd_writer = None
        self._tel_file = self._tel_writer = None