import csv
from datetime import datetime
from pathlib import Path

class LogFile:
    def __init__(self, folder):
        self._folder = Path(folder)
        self._file = None
        self._writer = None

    def open(self):
        self.close()
        self._folder.mkdir(exist_ok=True)
        path = self._folder / f"{datetime.now():%Y-%m-%d_%H%M%S}_log_file.csv"
        self._file = open(path, "a", newline="", encoding="utf-8")
        self._writer = csv.writer(self._file)

        self._writer.writerow(["Timestamp", "Direction", "Data"])
        self._file.flush()
        return path

    def write(self, kind, text):
        stamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        if self._file:
            try:
                self._writer.writerow([stamp, kind, text])
                self._file.flush()
            except OSError:
                self._file = None
                self._writer = None
        return f"[{stamp}] {kind}: {text}"

    def close(self):
        if self._file:
            try:
                self._file.close()
            except OSError:
                pass

            self._file = None
            self._writer = None